"""Génère un projet Power BI (pbip/) à partir du .pbix, avec les données intégrées au modèle.

Usage (depuis la racine du dépôt) :
    pip install pbixray
    python scripts/build_pbip.py 5_Projet_BI_Groupe4_PowerBI_suivi_devis.pbix pbip
"""
import json, os, sys, uuid, zipfile
import pandas as pd
from pbixray import PBIXRay

NAME = 'IT4Logs_suivi_devis'
source, out = sys.argv[1], sys.argv[2]
m = PBIXRay(source)
auto = lambda t: t.startswith(('LocalDateTable_', 'DateTableTemplate_'))
tables = [t for t in m.tables if not auto(t)]
cols = m.tmschema_columns
measures = m.dax_measures
calculated = {r.TableName: r.Expression.strip() for r in m.dax_tables.itertuples() if not auto(r.TableName)}
# Formats : entiers pour les comptages, pourcentages pour les taux
FORMATS = {'Nombre_devis': '0', 'Nb_Devis_Brouillon': '0', 'Nb_Devis_Accepté': '0',
           'Nb_Devis_Annulé': '0', 'CLV_estimation': '0'}
TYPES = {2: ('string', 'text'), 6: ('int64', 'Int64.Type'), 8: ('double', 'number'), 9: ('dateTime', 'date')}
SUMMARIZE = {1: 'default', 2: 'none', 3: 'sum'}

def write(path, content):
    path = os.path.join(out, path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if isinstance(content, (dict, list)):
        content = json.dumps(content, ensure_ascii=False, indent=2)
    with open(path, 'wb') as f:
        f.write(content if isinstance(content, bytes) else content.encode('utf-8'))

def mval(v):
    if pd.isna(v):
        return 'null'
    if isinstance(v, pd.Timestamp):
        return f'#date({v.year}, {v.month}, {v.day})'
    if isinstance(v, str):
        return '"' + v.replace('"', '""') + '"'
    return str(int(v)) if float(v).is_integer() else str(float(v))

def mname(n):
    return n if n.isidentifier() and n.isascii() else f'#"{n}"'

model_tables = []
for t in tables:
    info = cols[(cols.TableName == t) & (cols.Type != 3)]
    if t in calculated:  # table UNION : mêmes colonnes que Image_commerciale
        info = cols[(cols.TableName == 'Image_commerciale') & (cols.Type != 3)]
    data = m.get_table(t)
    columns, mtypes = [], []
    for c in info.itertuples():
        dtype, mtype = TYPES[int(c.DataType)]
        col = {'name': c.Name, 'dataType': dtype, 'sourceColumn': c.Name,
               'summarizeBy': SUMMARIZE.get(int(c.SummarizeBy), 'none')}
        if t in calculated:
            col.update(type='calculatedTableColumn', isNameInferred=True, isDataTypeInferred=True,
                       sourceColumn=f'Image_commerciale[{c.Name}]')
        if isinstance(c.DataCategory, str):
            col['dataCategory'] = c.DataCategory
        if isinstance(c.FormatString, str):
            col['formatString'] = c.FormatString
        columns.append(col)
        mtypes.append(f'{mname(c.Name)} = {mtype}')
    if t in calculated:
        src = {'type': 'calculated', 'expression': calculated[t].split('\n')}
    else:
        rows = [', '.join(mval(v) for v in r) for r in data[[c.Name for c in info.itertuples()]].itertuples(index=False)]
        expr = ['let', f'    Source = #table(type table [{", ".join(mtypes)}], {{']
        expr += [f'        {{{r}}}' + (',' if i < len(rows) - 1 else '') for i, r in enumerate(rows)]
        expr += ['    })', 'in', '    Source']
        src = {'type': 'm', 'expression': expr}
    table = {'name': t, 'columns': columns,
             'partitions': [{'name': t, 'mode': 'import', 'source': src}]}
    own = measures[measures.TableName == t]
    if len(own):
        table['measures'] = []
        for r in own.itertuples():
            item = {'name': r.Name, 'expression': r.Expression.strip().split('\n')}
            if r.Name.startswith('Taux_'):
                item['formatString'] = '0.0 %;-0.0 %;0.0 %'
            elif r.Name in FORMATS:
                item['formatString'] = FORMATS[r.Name]
            table['measures'].append(item)
    model_tables.append(table)

relationships = []
for r in m.relationships.itertuples():
    if auto(str(r.ToTableName)) or auto(str(r.FromTableName)):
        continue
    rel = {'name': str(uuid.uuid5(uuid.NAMESPACE_URL, f'{r.FromTableName}.{r.FromColumnName}>{r.ToTableName}')),
           'fromTable': r.FromTableName, 'fromColumn': r.FromColumnName,
           'toTable': r.ToTableName, 'toColumn': r.ToColumnName}
    if r.Cardinality == '1:1':
        rel['fromCardinality'] = 'one'
    if r.CrossFilteringBehavior == 'Both':
        rel['crossFilteringBehavior'] = 'bothDirections'
    if not r.IsActive:
        rel['isActive'] = False
    relationships.append(rel)

write(f'{NAME}.SemanticModel/model.bim', {
    'compatibilityLevel': 1567,
    'model': {'culture': 'fr-FR', 'defaultPowerBIDataSourceVersion': 'powerBI_V3',
              'tables': model_tables, 'relationships': relationships,
              'annotations': [{'name': '__PBI_TimeIntelligenceEnabled', 'value': '0'}]}})
write(f'{NAME}.SemanticModel/definition.pbism', {'version': '1.0', 'settings': {}})

with zipfile.ZipFile(source) as z:
    write(f'{NAME}.Report/report.json', json.loads(z.read('Report/Layout').decode('utf-16-le')))
    for n in z.namelist():
        if n.startswith(('Report/StaticResources/', 'Report/CustomVisuals/')):
            write(f'{NAME}.Report/' + n[len('Report/'):], z.read(n))
write(f'{NAME}.Report/definition.pbir', {'version': '1.0',
      'datasetReference': {'byPath': {'path': f'../{NAME}.SemanticModel'}}})
write(f'{NAME}.pbip', {'version': '1.0', 'artifacts': [{'report': {'path': f'{NAME}.Report'}}],
      'settings': {'enableAutoRecovery': True}})
write('.gitignore', '**/.pbi/localSettings.json\n**/.pbi/cache.abf\n')
