# Problèmes connus

## Indicateurs et visuels (non corrigés dans le `.pbix`)

| Élément | Constat | Correction possible |
|---|---|---|
| `CLV_estimation` | Additionne les devis « Brouillon », donc pas un chiffre d'affaires réalisé ni une CLV au sens usuel | Partir des devis acceptés et définir la formule métier |
| `Taux_Taxe_Moyenne` | Divise la taxe par le TTC ; un taux de taxe se calcule sur le HT | Diviser par `SUM(montant_total_ht)` |
| `Delais_traitement_devis` | Retourne tantôt un texte, tantôt un nombre ; fait la différence de deux moyennes | Calculer le délai par devis et toujours retourner un nombre |
| Carte « Nb de clients amenés » | Utilise `MIN(nom_client)` : affiche un nom | Nombre distinct de clients |
| Carte « Pourcentage Objectif » | Compte les valeurs de `pourcentage_objectif` | Afficher la valeur (moyenne ou max) |
| Graphique « Montant HT par type de prestation » | Utilise le montant TTC | Utiliser `montant_total_ht` ou corriger le titre |

## Données et reproductibilité

* **Statut « Accepté »** : les mesures le filtrent, mais la vue SQL produit « Confirmé » et jamais « Accepté ». La transformation éventuelle était dans Talend, absent du dépôt.
* **Échantillon CSV** : toutes les lignes sont au statut « Brouillon ».
* **Jobs Talend** : non disponibles ; le DWH ne peut pas être reconstruit à partir de ce dépôt.
* **Tables `dsid_raw`** : pas de script de création.
* **Montants** : `integer` dans le DWH, les décimales sont perdues.
* **Docker Compose** : référence des dossiers absents (`../dbt`, `../json-server-api`, `./config`, `./addons`) et un service dbt sans projet dbt ; Talend n'y figure pas.
* **API JSON** : les deux fichiers d'exemple ont des structures et des identifiants différents.
* **Power Query** : le chemin du fichier Excel est local, et son nom diffère du fichier présent dans le dépôt.
