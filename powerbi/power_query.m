// Extrait du .pbix. L’hôte de la base et le dossier local sont remplacés par des marqueurs.

// ===== Client =====
let
    Source = PostgreSQL.Database("<DB_HOST>:5434", "projet_bi"),
    dsid_dwh_client = Source{[Schema="dsid_dwh",Item="client"]}[Data],
    #"Lignes vides supprimées" = Table.SelectRows(dsid_dwh_client, each not List.IsEmpty(List.RemoveMatchingItems(Record.FieldValues(_), {"", null}))),
    #"Lignes filtrées" = Table.SelectRows(#"Lignes vides supprimées", each ([ville_client] <> null)),
    #"Colonnes supprimées" = Table.RemoveColumns(#"Lignes filtrées",{"previous_etat_client", "scd_start", "scd_end", "scd_active", "scd_version"}),
    #"Doublons supprimés" = Table.Distinct(#"Colonnes supprimées", {"id_client", "nom_client", "ville_client", "etat_client"}),
    #"Colonnes supprimées1" = Table.RemoveColumns(#"Doublons supprimés",{"dsid_dwh.faits_devis"}),
    #"Valeur remplacée" = Table.ReplaceValue(#"Colonnes supprimées1",null,"Bretagne",Replacer.ReplaceValue,{"etat_client"}),
    #"Valeur remplacée1" = Table.ReplaceValue(#"Valeur remplacée","Vinh","Entreprise de Vinh",Replacer.ReplaceText,{"nom_client"}),
    #"Valeur remplacée2" = Table.ReplaceValue(#"Valeur remplacée1","Malika","Entreprise de Malika",Replacer.ReplaceText,{"nom_client"})
in
    #"Valeur remplacée2"

// ===== Commerciale =====
let
    Source = PostgreSQL.Database("<DB_HOST>:5434", "projet_bi"),
    dsid_dwh_commerciale = Source{[Schema="dsid_dwh",Item="commerciale"]}[Data],
    #"Colonnes supprimées" = Table.RemoveColumns(dsid_dwh_commerciale,{"previous_profil", "scd_start", "scd_end", "scd_active", "scd_version"}),
    #"dsid_dwh.faits_devis développé" = Table.ExpandTableColumn(#"Colonnes supprimées", "dsid_dwh.faits_devis", {"id_commerciale"}, {"dsid_dwh.faits_devis.id_commerciale"}),
    #"Valeur remplacée" = Table.ReplaceValue(#"dsid_dwh.faits_devis développé","Moïse","Moise",Replacer.ReplaceText,{"nom_commercial"}),
    #"Colonnes permutées" = Table.ReorderColumns(#"Valeur remplacée",{"pourcentage_objectif", "nom_commercial", "profil", "id_commerciale", "id_commercial_src"}),
    #"Doublons supprimés" = Table.Distinct(#"Colonnes permutées", {"nom_commercial"}),
    #"Colonnes supprimées1" = Table.RemoveColumns(#"Doublons supprimés",{"dsid_dwh.faits_devis.id_commerciale"})
in
    #"Colonnes supprimées1"

// ===== Date =====
let
    Source = PostgreSQL.Database("<DB_HOST>:5434", "projet_bi"),
    dsid_dwh_date = Source{[Schema="dsid_dwh",Item="date"]}[Data],
    #"Colonnes supprimées" = Table.RemoveColumns(dsid_dwh_date,{"scd_start", "scd_end", "scd_version", "scd_active", "previous_date_de_validation"}),
    #"Doublons supprimés" = Table.Distinct(#"Colonnes supprimées", {"id_devis"}),
    #"Colonnes supprimées1" = Table.RemoveColumns(#"Doublons supprimés",{"dsid_dwh.faits_devis"})
in
    #"Colonnes supprimées1"

// ===== Faits_devis =====
let
    Source = PostgreSQL.Database("<DB_HOST>:5434", "projet_bi"),
    dsid_dwh_faits_devis = Source{[Schema="dsid_dwh",Item="faits_devis"]}[Data],
    #"Colonnes supprimées" = Table.RemoveColumns(dsid_dwh_faits_devis,{"dsid_dwh.client", "dsid_dwh.commerciale", "dsid_dwh.date", "dsid_dwh.produit", "dsid_dwh.statut_devis"}),
    #"Doublons supprimés" = Table.Distinct(#"Colonnes supprimées", {"id_devis"})
in
    #"Doublons supprimés"

// ===== Produit =====
let
    Source = PostgreSQL.Database("<DB_HOST>:5434", "projet_bi"),
    dsid_dwh_produit = Source{[Schema="dsid_dwh",Item="produit"]}[Data],
    #"Colonnes supprimées" = Table.RemoveColumns(dsid_dwh_produit,{"scd_start", "scd_end", "scd_active", "scd_version"}),
    #"Valeur remplacée" = Table.ReplaceValue(#"Colonnes supprimées",47,45,Replacer.ReplaceValue,{"id_produit"}),
    #"Colonnes supprimées1" = Table.RemoveColumns(#"Valeur remplacée",{"dsid_dwh.faits_devis"}),
    #"Colonne conditionnelle ajoutée" = Table.AddColumn(#"Colonnes supprimées1", "Categories_produit", each if [type_prestation] = "Licence annuelle" then "All / Saleable / licence" else "All / Saleable / Services"),
    #"Colonnes supprimées2" = Table.RemoveColumns(#"Colonne conditionnelle ajoutée",{"categorie_produit"}),
    #"Type modifié" = Table.TransformColumnTypes(#"Colonnes supprimées2",{{"Categories_produit", type text}})
in
    #"Type modifié"

// ===== Statut_devis =====
let
    Source = PostgreSQL.Database("<DB_HOST>:5434", "projet_bi"),
    dsid_dwh_statut_devis = Source{[Schema="dsid_dwh",Item="statut_devis"]}[Data],
    #"Colonnes supprimées" = Table.RemoveColumns(dsid_dwh_statut_devis,{"previous_libelle_statut", "scd_start", "scd_end", "dsid_dwh.faits_devis"})
in
    #"Colonnes supprimées"

// ===== Image_commerciale =====
let
    Source = Excel.Workbook(File.Contents("<LOCAL_FOLDER>\Préparation des données en image.xlsx"), null, true),
    Image_commerciale_Table = Source{[Item="Image_commerciale",Kind="Table"]}[Data],
    #"Type modifié" = Table.TransformColumnTypes(Image_commerciale_Table,{{"Nom_commerciale", type text}, {"Lien d'image", type text}})
in
    #"Type modifié"

// ===== Image_defaut =====
let
    Source = Excel.Workbook(File.Contents("<LOCAL_FOLDER>\Préparation des données en image.xlsx"), null, true),
    Image_defaut_Table = Source{[Item="Image_defaut",Kind="Table"]}[Data],
    #"Type modifié" = Table.TransformColumnTypes(Image_defaut_Table,{{"Nom_commerciale", type text}, {"Lien d'image", type text}})
in
    #"Type modifié"
