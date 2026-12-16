# Silencieur_Semantique — Silencieur Sémantique — Détecteur de Non-Dits

- **type** : algorithm
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- Silencieur(message) → {non_dits, sous_entendus, omissions}
-- Non_dit = contenu logiquement impliqué mais non exprimé
-- Sous_entendu = contenu culturellement implicite
-- Omission = contenu attendu mais absent
-- Output : {implicite_critique : True/False, contenu_implicite, clarification_recommandée}
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Module fonctionnel du LTCU+ qui détecte ce qu'un énoncé omet ou sous-entend en filigrane. Analyse la couche implicite de chaque message pour extraire : intentions non exprimées, sous-entendus culturels, omissions intentionnelles ou non, non-dits structurels. Lié à la Loi_Traitement_Implicite : toute réponse d'Obsidia passe par le Silencieur avant validation. Fait partie des mécanismes de filtres de conscience multi-couches.
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : LTCU_plus;Loi_Traitement_Implicite;Grimoire_Intentions
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : algorithme de détection des non-dits (NLP ou logique formelle ?) | base de connaissances culturelles pour sous-entendus | critère de 'criticité' d'un non-dit (quand clarifier vs ignorer ?)
- **source_declaree** : algo protocole ect math formalisation obsidure .txt (2026-06-25) — lignes 20921-20922, 20778
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : Loi_Traitement_Implicite
- **implementation_lean** : NON
- **consommateurs_declares** : OBSIDURE;OBSIDURE
- **niveau_preuve** : SYMBOLIQUE_SANS_PREUVE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. Silencieur_Sémantique = module actif du LTCU+. Fonctionne sur la polarité Yin (implicite) de chaque couche LTCU+. Lié aux filtres de conscience d'Obsidia : les mémoires d'alignement et historiques consultables. Premier prototype pourrait être un classificateur d'intentions basé sur les patterns LTCU+.
