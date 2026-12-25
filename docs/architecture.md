# Architecture

## Sources

* **Odoo 17** : la vue `public.suivi_devis` ([../1_vue_suivi_devis.sql](../1_vue_suivi_devis.sql)) joint devis, lignes, clients, commerciaux et produits. Elle filtre la société `IT4Logs` et les devis créés à partir du 2025-03-02.
* **API JSON simulée** : par commercial, `id_commercial`, `profil_commercial` et `objectifs` (`total`, `atteints`, `pourcentage_atteint`).

## Couches PostgreSQL

| Schéma | Rôle | Tables |
|---|---|---|
| `dsid_raw` | Copie brute des sources | `suivi_devis`, `info_commercial` (visibles sur le schéma `.jpg`, absentes du script SQL) |
| `dsid_wrk` | Staging et ODS | `suivi_devis_staging`, `suivi_devis_ods` |
| `dsid_dwh` | Schéma en étoile lu par Power BI | voir ci-dessous |

## Schéma en étoile (DWH)

Fait : `faits_devis` (`montant_total_ht`, `montant_total_ttc`, `id_devis` et les clés des dimensions).

| Dimension | Clé | Historisation |
|---|---|---|
| `client` | `id_client` | colonnes `scd_*`, `previous_etat_client` |
| `commerciale` | `id_commerciale` | colonnes `scd_*`, `previous_profil` |
| `produit` | `id_produit` | colonnes `scd_*` |
| `date` | `id_date` (une ligne liée à un devis) | colonnes `scd_*`, `previous_date_de_validation` |
| `statut_devis` | `id_statut` (une ligne liée à un devis) | `scd_start`, `scd_end`, `previous_libelle_statut` |

## Préparation dans Power BI

Détail dans [../powerbi/power_query.m](../powerbi/power_query.m).

* Toutes les tables DWH : suppression des colonnes d'historisation.
* `Faits_devis`, `Date` : dédoublonnage sur `id_devis`.
* `Client` : lignes sans ville exclues ; état vide remplacé par « Bretagne » ; « Vinh » et « Malika » renommés « Entreprise de … ».
* `Commerciale` : « Moïse » remplacé par « Moise » ; dédoublonnage sur le nom.
* `Produit` : `id_produit` 47 remplacé par 45 ; catégorie recalculée à partir de `type_prestation`.
* `Image_commerciale`, `Image_defaut` : chargées depuis un fichier Excel local ; `Photo_commerciale` est leur union.

## Chemin de filtrage

La relation `Statut_devis[id_statut]` → `Faits_devis` est **inactive**. Le statut filtre les faits par la chaîne active `Statut_devis` ↔ `Date` ↔ `Faits_devis` (sur `id_devis`, 1:1, dans les deux sens). Voir [../powerbi/model.md](../powerbi/model.md).
