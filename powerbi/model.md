# Modèle de données Power BI

Extrait du .pbix. Les tables de dates automatiques sont omises.

## Relations

| De | Vers | Cardinalité | Filtrage croisé | Active |
|---|---|---|---|---|
| Date[id_devis] | Faits_devis[id_devis] | 1:1 | Both | oui |
| Faits_devis[id_produit] | Produit[id_produit] | M:1 | Single | oui |
| Commerciale[nom_commercial] | Image_commerciale[Nom_commerciale] | 1:1 | Both | oui |
| Photo_commerciale[Nom_commerciale] | Commerciale[nom_commercial] | 1:1 | Both | oui |
| Statut_devis[id_statut] | Faits_devis[id_statut] | 1:1 | Both | non |
| Faits_devis[id_client] | Client[id_client] | M:1 | Single | oui |
| Faits_devis[id_commerciale] | Commerciale[id_commerciale] | M:1 | Single | oui |
| Statut_devis[id_devis] | Date[id_devis] | 1:1 | Both | oui |

## Colonnes

| Table | Colonne | Type |
|---|---|---|
| Client | nom_client | string |
| Client | ville_client | string |
| Client | etat_client | string |
| Client | id_client_src | Int64 |
| Client | id_client | Int64 |
| Commerciale | pourcentage_objectif | Int64 |
| Commerciale | nom_commercial | string |
| Commerciale | profil | string |
| Commerciale | id_commerciale | Int64 |
| Commerciale | id_commercial_src | Int64 |
| Date | id_date | Int64 |
| Date | id_devis | Int64 |
| Date | date_de_creation | datetime64[ns] |
| Date | date_de_validation | datetime64[ns] |
| Faits_devis | id_client | Int64 |
| Faits_devis | id_produit | Int64 |
| Faits_devis | montant_total_ht | Int64 |
| Faits_devis | montant_total_ttc | Int64 |
| Faits_devis | id_statut | Int64 |
| Faits_devis | id_fait | Int64 |
| Faits_devis | id_devis | Int64 |
| Faits_devis | id_date | Int64 |
| Faits_devis | id_commerciale | Int64 |
| Image_commerciale | Nom_commerciale | string |
| Image_commerciale | Lien d'image | string |
| Image_defaut | Nom_commerciale | string |
| Image_defaut | Lien d'image | string |
| Photo_commerciale | Nom_commerciale | string |
| Photo_commerciale | Lien d'image | string |
| Produit | id_produit | Float64 |
| Produit | nom_produit | string |
| Produit | type_prestation | string |
| Produit | id_produit_src | Int64 |
| Produit | Categories_produit | string |
| Statut_devis | id_statut | Int64 |
| Statut_devis | id_devis | Int64 |
| Statut_devis | code_statut | string |
| Statut_devis | libelle_statut | string |
