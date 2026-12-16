# Critic_Trio — Critic Trio — Évaluation Multidimensionnelle des Sorties

- **type** : model
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- Critic_Trio : sortie → score_global
-- Score_Cohérence = f(perplexité, contradictions)
-- Score_Nouveauté = Self-BLEU + distance_embedding + pénalité_répétition
-- Score_Utilité = g(critères_domaine) ∈ {preuve_valide, code_compilable, plan_exploitable}
-- Score_Harmonie = h(symétrie, φ, proportions)
-- Score_Global = Balance_pondérée(Cohérence, Nouveauté, Utilité, Harmonie | domaine)
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Module d'évaluation combinant quatre critères : (1) Cohérence : perplexité dans un couloir cible, absence de contradictions locales. (2) Nouveauté : score Self-BLEU, distance d'embedding, pénalité de répétition. (3) Utilité : critères métier-domaines (preuve valide, code compilable, plan exploitable). (4) Harmonie : respect des contraintes universelles (symétrie, φ, proportions). Scalarisation via la balance mathématique avec pondérations spécialisées par domaine.
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : PatchMixer;CreativeKernel;Balance_Exponentielle;Phi_St
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : pondérations de la balance par domaine (math, code, narratif...) | formule exacte de Score_Cohérence (seuils de perplexité) | définition formelle de 'contradiction locale' | critère de φ (nombre d'or) dans Score_Harmonie
- **source_declaree** : algo protocole ect math formalisation obsidure .txt (2026-06-25) — lignes 19067-19073
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : CreativeKernel;PatchMixer
- **implementation_lean** : NON
- **consommateurs_declares** : OBSIDURE;OBSIDURE
- **niveau_preuve** : SYMBOLIQUE_SANS_PREUVE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. Critic_Trio est le module d'évaluation final du pipeline CreativeKernel → PatchMixer → Critic_Trio. Le score Harmonie intègre φ (nombre d'or) et les symétries comme régulariseurs universels. Lien avec AVDR : le Critic_Trio correspond à la phase 'Résonner' (R) de l'AVDR.
