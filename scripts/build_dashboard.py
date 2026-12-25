"""Génère dashboard/index.html (version interactive sans Power BI) à partir du .pbix.

Usage (depuis la racine du dépôt) :
    pip install pbixray
    python scripts/build_dashboard.py 5_Projet_BI_Groupe4_PowerBI_suivi_devis.pbix
"""
import json, os, sys
from pbixray import PBIXRay

m = PBIXRay(sys.argv[1])
t = m.get_table
day = lambda s: s.dt.strftime('%Y-%m-%d')
d = t('Faits_devis')
dates = t('Date')[['id_date', 'date_de_creation', 'date_de_validation']]
dates = dates.assign(creation=day(dates.date_de_creation), validation=day(dates.date_de_validation))
d = (d.merge(dates, on='id_date', how='left')
      .merge(t('Statut_devis')[['id_devis', 'libelle_statut']], on='id_devis', how='left')
      .merge(t('Client'), on='id_client', how='left')
      .merge(t('Commerciale'), on='id_commerciale', how='left')
      .merge(t('Produit'), on='id_produit', how='left'))
d = d.rename(columns={'id_devis': 'devis', 'montant_total_ht': 'ht', 'montant_total_ttc': 'ttc',
                      'libelle_statut': 'statut', 'nom_client': 'client', 'ville_client': 'ville',
                      'etat_client': 'etat', 'nom_commercial': 'commercial',
                      'pourcentage_objectif': 'objectif', 'nom_produit': 'produit', 'type_prestation': 'type'})
keys = ['devis', 'produit', 'type', 'client', 'ville', 'etat', 'statut', 'creation', 'validation',
        'commercial', 'profil', 'objectif', 'ht', 'ttc']
assert not d[keys].isna().any().any(), 'jointure incomplète'
data = json.dumps(json.loads(d[keys].to_json(orient='records')), ensure_ascii=False).replace('<', '\\u003c')
here = os.path.dirname(os.path.abspath(__file__))
html = open(os.path.join(here, 'dashboard_template.html'), encoding='utf-8').read()
os.makedirs('dashboard', exist_ok=True)
open('dashboard/index.html', 'w', encoding='utf-8').write(html.replace('/*DATA*/[]', data))
print(len(d), 'devis, HT', int(d.ht.sum()), 'TTC', int(d.ttc.sum()))
