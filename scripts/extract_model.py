"""Régénère le dossier powerbi/ à partir du .pbix.

Usage (depuis la racine du dépôt) :
    pip install pbixray
    python scripts/extract_model.py 5_Projet_BI_Groupe4_PowerBI_suivi_devis.pbix powerbi
"""
import sys,re,os
from pbixray import PBIXRay
m=PBIXRay(sys.argv[1]); out=sys.argv[2]; os.makedirs(out,exist_ok=True)
auto=lambda t:t.startswith(('LocalDateTable_','DateTableTemplate_'))
def scrub(s):
    s=re.sub(r'\b\d{1,3}(\.\d{1,3}){3}(:\d+)',r'<DB_HOST>\2',s)
    return re.sub(r'C:\\Users\\[^"]*\\',r'<LOCAL_FOLDER>\\',s)
def w(name,head,body):
    open(f'{out}/{name}','w',encoding='utf-8').write(head+'\n'+body.rstrip()+'\n')
b=''
for r in m.dax_measures.itertuples():
    b+=f'\n// Table: {r.TableName}\n{r.Name} =\n{r.Expression.strip()}\n'
for r in m.dax_tables.itertuples():
    if not auto(r.TableName): b+=f'\n// Calculated table\n{r.TableName} =\n{r.Expression.strip()}\n'
w('measures.dax','// Extrait du .pbix avec pbixray. Copie en lecture seule : le .pbix fait foi.',b)
b='| De | Vers | Cardinalité | Filtrage croisé | Active |\n|---|---|---|---|---|\n'
for r in m.relationships.itertuples():
    if auto(str(r.ToTableName)): continue
    b+=f'| {r.FromTableName}[{r.FromColumnName}] | {r.ToTableName}[{r.ToColumnName}] | {r.Cardinality} | {r.CrossFilteringBehavior} | {"oui" if r.IsActive else "non"} |\n'
b+='\n## Colonnes\n\n| Table | Colonne | Type |\n|---|---|---|\n'
for r in m.schema.itertuples():
    if not auto(r.TableName): b+=f'| {r.TableName} | {r.ColumnName} | {r.PandasDataType} |\n'
w('model.md','# Modèle de données Power BI\n\nExtrait du .pbix. Les tables de dates automatiques sont omises.\n\n## Relations\n',b)
b=''
for r in m.power_query.itertuples():
    b+=f'\n// ===== {r.TableName} =====\n{scrub(r.Expression.strip())}\n'
w('power_query.m','// Extrait du .pbix. L’hôte de la base et le dossier local sont remplacés par des marqueurs.',b)
