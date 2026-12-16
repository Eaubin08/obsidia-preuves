# ARS — ARS — Agents-Routes-Systèmes

- **type** : model
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- ARS : Graphe G = (V, E) où V = agents, E = routes
-- Scoring(agent, tâche) = Σ(capability_tag ∩ intent_tag) * weight + context_fit + KPI_history
-- Sélection : agent* = argmax_{a ∈ agents_idle} Scoring(a, tâche)
-- Arbitrage : UCB(a) = Score(a) + c * sqrt(log(t) / n_a)
-- Promotions : Promote si KPI_avg↑ ∧ fail_rate↓
-- Demotions : Demote si fail_rate↑ ∨ non-conformité(Double_Filtre)
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Système de sélection et d'orchestration des agents obsidiens basé sur un graphe dirigé (Routes). ARS = Agents (qui agit) + Routes (chemin de l'agent) + Systèmes (environnement). Router de tâches : Entrée (Intent, Contexte, Contraintes, Langage 16D) → Scoring (Match = Σ(capability_tag ∩ intent_tag) * weight + context_fit + KPI_history) → Arbitrage (Bandits multi-bras UCB + règles éthiques Double Filtre) → Planification (file prioritaire + deadlines, dependencies). États d'un agent : idle → candidate → active → review → (promote | demote | sleep).
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : AVDR;Langage_Total_Obsidien;Agents_Types_Obsidia;Reseau_Phéromones
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : liste des capability_tags et leur définition formelle | valeur de c dans UCB (exploration/exploitation) | formule du KPI_history (fenêtre temporelle ?) | définition de context_fit
- **source_declaree** : algo protocole ect math formalisation obsidure .txt (2026-06-25) — lignes 18477, 18581-18583, 18808-18819
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : Langage_Total_Obsidien
- **implementation_lean** : NON
- **consommateurs_declares** : OBSIDURE;OBSIDURE
- **niveau_preuve** : SYMBOLIQUE_SANS_PREUVE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. ARS est le moteur de sélection et d'orchestration des agents. Lien avec Réseau_Phéromones : les signaux phéromonaux alimentent le scoring ARS. Lien avec Double_Filtre : arbitrage éthique intégré dans l'UCB. Lien avec Langage_Total_Obsidien : l'entrée ARS utilise les dimensions 7 (domaine) et 8 (hiérarchie) du Langage 16D.
