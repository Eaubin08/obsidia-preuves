# Grimoire_Intentions — Grimoire des Intentions — Journal Éthique des Actes

- **type** : model
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- Grimoire : (action, agent, t) → (intention_LTCU, trace_ethique)
-- Entrée : {action: str, agent: id, timestamp: t}
-- Sortie : {intention: LTCU+(intention), dimension_éthique: score, contexte: LTCU+(contexte)}
-- Audit : ∀ action a, ∃ entrée dans Grimoire(a)
-- Requête : Grimoire.query(agent=X, time_range=[t1,t2]) → {actions, intentions, cohérence_éthique}
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Module du LTCU+ qui journalise les intentions associées aux actions (humaines ou IA) en langage LTCU+. Garde une trace 'éthique' ou 'motivationnelle' de chaque acte. Permet d'auditer rétrospectivement pourquoi une décision a été prise et quelle intention la guidait. Distinct du Journal_des_Illusions (qui trace les hypothèses factuelles) : le Grimoire trace les intentions et motivations.
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : LTCU_plus;Journal_des_Illusions;Silencieur_Semantique;AVDR
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : format LTCU+ d'encodage de l'intention (quelle couche dominante ?) | métriques du score de dimension_éthique | politique de rétention et d'accès (qui peut lire le Grimoire ?)
- **source_declaree** : algo protocole ect math formalisation obsidure .txt (2026-06-25) — lignes 20931-20933
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : Journal_des_Illusions
- **implementation_lean** : NON
- **consommateurs_declares** : OBSIDURE;OBSIDURE
- **niveau_preuve** : SYMBOLIQUE_SANS_PREUVE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. Grimoire_Intentions est la mémoire éthique d'Obsidia. Complémentaire du Journal_des_Illusions (faits) : le Grimoire capture les intentions derrière les actes. Lié aux 'filtres de conscience multi-couches' et aux 'mémoires d'alignement'. Fiche détaillée rédigée à son sujet dans le corpus source.
