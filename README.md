# Projet BI : suivi des devis avant-vente (IT4Logs)

Datamart en étoile et tableau de bord Power BI pour analyser les **devis avant-vente** d'IT4Logs, une entreprise fictive. Projet d'étude (groupe 4).

## Objectifs

* Suivre la performance commerciale (total et moyenne des devis HT/TTC).
* Analyser les devis par client, commercial, produit, statut et date.
* Aider à la décision avec des tableaux de bord interactifs.

## Chaîne de données

```
Odoo (devis simulés) ── vue SQL suivi_devis ──┐
                                              ├─ Talend ─> PostgreSQL (raw → staging → ODS → DWH) ─> Power BI
API JSON simulée (objectifs des commerciaux) ─┘
```

Les jobs Talend ne sont **pas** dans ce dépôt : les règles de transformation entre les sources et le DWH ne peuvent pas y être vérifiées.

## Tableau de bord sans Power BI

[dashboard/index.html](dashboard/index.html) reproduit les pages du rapport avec des filtres interactifs. C'est un seul fichier, sans serveur ni dépendance : l'ouvrir dans un navigateur.

## Projet Power BI (PBIP)

Ouvrir `pbip/IT4Logs_suivi_devis.pbip` avec Power BI Desktop (Windows), puis cliquer sur **Actualiser**. Les données sont intégrées au modèle : aucune base n'est nécessaire.

Ce projet est **généré** à partir du `.pbix` par un script et n'a pas encore été ouvert dans Power BI Desktop. Différences avec le `.pbix` : sources PostgreSQL et Excel remplacées par un instantané des données, tables de dates automatiques retirées.

## Par où commencer (humains et assistants IA)

Les fichiers `.pbix`, `.xlsx` et `.jpg` sont binaires. Leur contenu utile est décrit en texte ici :

| Fichier | Contenu |
|---|---|
| [docs/indicateurs.md](docs/indicateurs.md) | Définition de chaque indicateur et glossaire |
| [docs/architecture.md](docs/architecture.md) | Sources, couches, schéma en étoile, préparation dans Power BI |
| [docs/problemes_connus.md](docs/problemes_connus.md) | Limites et erreurs connues, à lire avant d'interpréter les chiffres |
| [powerbi/measures.dax](powerbi/measures.dax) | Mesures et table calculée DAX |
| [powerbi/model.md](powerbi/model.md) | Relations et colonnes du modèle |
| [powerbi/power_query.m](powerbi/power_query.m) | Requêtes Power Query |
| [pbip/IT4Logs_suivi_devis.SemanticModel/model.bim](pbip/IT4Logs_suivi_devis.SemanticModel/model.bim) | Modèle complet en JSON, avec les données |
| [pbip/IT4Logs_suivi_devis.Report/report.json](pbip/IT4Logs_suivi_devis.Report/report.json) | Pages et visuels du rapport |
| [scripts/](scripts/) | Régénèrent `powerbi/`, `pbip/` et `dashboard/` après une modification du `.pbix` |

## Fichiers du projet

| Fichier | Contenu |
|---|---|
| `1_vue_suivi_devis.sql` | Vue Odoo `public.suivi_devis` (une ligne par ligne de devis) |
| `1_Projet_BI_Groupe4_Vue_suivi_devis.csv` | Échantillon exporté de la vue |
| `2_db.json`, `7_Projet_BI_Groupe4_Json-Server.json` | Exemples de données de l'API des commerciaux |
| `2_Projet_BI_Groupe4_MPD_suivi_devis.jpg` | Schéma physique (export pgAdmin) |
| `3_projet_BI_Groupe4_MPD_suivi_devis.sql` | Création des tables `dsid_dwh` et `dsid_wrk` |
| `3_docker-compose.yml` | Environnement local : Odoo, PostgreSQL, pgAdmin, json-server |
| `5_Projet_BI_Groupe4_PowerBI_suivi_devis.pbix` | Rapport Power BI |
| `Préparation des photos des commerciaux.xlsx` | Liens des images des commerciaux |
| `Logo_IT4Logs.png` | Logo |

## Pages du rapport Power BI

### Accueil

Page d'accueil et navigation.

![Page Accueil](https://github.com/user-attachments/assets/436a8eac-9b8a-4f32-bb44-d2afcc98fad6)

### Base de données

Tableau détaillé : produit, client, ville, état, statut, dates, commercial, montants HT et TTC.

![Page Base de données](https://github.com/user-attachments/assets/ef47b7d5-86bd-4fe6-9094-b8066c6236d5)

### Montant des devis

Totaux HT et TTC, taux de taxe moyen, montants et nombre de devis par date de validation.

![Page Montant des devis](https://github.com/user-attachments/assets/2ff5da80-5e33-4881-a50c-15fa52e7a537)

### Clients

Montant TTC par ville, état et client ; taux de conversion, de prospect et NO GO ; CLV estimée.

![Page Clients](https://github.com/user-attachments/assets/69cd6ea2-986d-4688-ad33-fe0f3e705bb2)

### Commerciale

Fiche d'un commercial (photo, profil, objectif), montant TTC apporté, nombre de devis, délai de traitement.

![Page Commerciale](https://github.com/user-attachments/assets/c85054c5-778e-4248-a991-60489f8315c9)

### Produit & Statut

Montants par type de prestation, statistiques par produit, répartition des statuts.

![Page Produit & Statut](https://github.com/user-attachments/assets/167e139c-68ab-4214-9c54-44af0d6f4cc4)
