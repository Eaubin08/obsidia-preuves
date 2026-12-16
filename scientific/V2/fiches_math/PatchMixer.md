# PatchMixer — PatchMixer — Recombinaison Multi-Échelle de Fragments Cognitifs

- **type** : algorithm
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- PatchMixer : {patch_1, ..., patch_k} → sortie_cohérente
-- k ∈ [3, 7] patchs sémantiques
-- Équivariance : ∀ patch_i, réécriture_équivalente(patch_i) ∈ glossaire_Obsidia
-- Lien_forcé : LLM doit relier patch_i et patch_{i+1} via phrase_charnière
-- Diversité : Self_BLEU(sorties) < seuil_répétition
-- Invariance : sens(sortie) ≈ sens(Σ patches)
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Module de recombinaison de fragments cognitifs (patchs) à différentes échelles temporelles et conceptuelles. Opération : (1) récupère 3-7 patchs sémantiques pertinents depuis la mémoire fractale, (2) applique des contraintes d'équivariance (réécritures équivalentes via glossaire Obsidia), (3) force les liens en obligeant le LLM à relier les patchs via des phrases-charnières plutôt que les juxtaposer, (4) génère la diversité sans perte de sens grâce aux contraintes d'invariance. Inspiré des recherches sur l'architecture PatchMixer pour les séries temporelles.
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : CreativeKernel;Critic_Trio;Memoire_Fractale;Nuage_Fractal
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : algorithme de sélection des 3-7 patchs (par densité du nuage fractal ?) | définition du glossaire Obsidia (équivariance) | format des phrases-charnières | seuil de Self-BLEU pour la diversité
- **source_declaree** : algo protocole ect math formalisation obsidure .txt (2026-06-25) — lignes 19061-19066
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : CreativeKernel;Critic_Trio;Nuage_Fractal
- **implementation_lean** : NON
- **consommateurs_declares** : OBSIDURE;OBSIDURE
- **niveau_preuve** : SYMBOLIQUE_SANS_PREUVE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. PatchMixer opère après CreativeKernel (bruit injecté) et avant Critic_Trio (évaluation). Les patchs sont récupérés depuis le Nuage_Fractal (zones denses). L'équivariance via le glossaire Obsidia = la réciproque comme réducteur d'espace (même idée sous différentes formes).
