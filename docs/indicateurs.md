# Indicateurs

Ce document décrit ce que les mesures **calculent réellement**. Le code complet est dans [../powerbi/measures.dax](../powerbi/measures.dax). Les écarts avec le nom de l'indicateur sont détaillés dans [problemes_connus.md](problemes_connus.md).

Une ligne de `Faits_devis` dans Power BI correspond à un devis (dédoublonnage sur `id_devis`).

| Mesure | Calcul |
|---|---|
| `Taux_Conversion_Client` | Devis au statut « Accepté » / tous les devis |
| `Taux_Prospect` | Devis au statut « Brouillon » / tous les devis |
| `Taux_NO_GO` | Devis au statut « Annulé » / tous les devis |
| `CLV_estimation` | Somme TTC des devis au statut « Brouillon » |
| `Nombre_devis` | Nombre de valeurs de `id_devis` dans les faits |
| `Moyenne_devis` | Moyenne du montant TTC |
| `Taux_Taxe_Moyenne` | (total TTC − total HT) / total TTC |
| `Delais_traitement_devis` | Date de validation moyenne − date de création moyenne, en jours ; texte « dans la journée » si < 1 |
| `Nb_Devis_Accepté` | Nombre de devis « Accepté » (0 si aucun) |
| `Nb_Devis_Annulé` | Nombre de devis « Annulé » (0 si aucun) |
| `Nb_Devis_Brouillon` | Nombre de devis « Brouillon » (0 si aucun) |
| `Photo_commerciale` | Lien de l'image du commercial sélectionné, sinon image par défaut |

## Glossaire

| Terme | Sens |
|---|---|
| Devis | Proposition chiffrée envoyée à un client |
| HT / TTC | Hors taxes / toutes taxes comprises |
| Commercial(e) | Vendeur responsable du devis |
| Prestation | Type de produit ou service vendu |
| Brouillon | Devis non finalisé (`draft` dans Odoo) |
| Envoyé / Confirmé / Bloqué / Annulé | États Odoo `sent` / `sale` / `done` / `cancel` |
| Accepté | Statut utilisé par les mesures ; la vue SQL ne le produit pas |
| CLV | *Customer Lifetime Value*, valeur d'un client sur la durée |
| SCD | *Slowly Changing Dimension*, historisation d'une dimension |
