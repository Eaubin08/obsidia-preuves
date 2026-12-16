# M_obs_t — M_obs(t) — Fonction moteur principal Obsidia

- **type** : formula
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- M_obs(t) = F(Σ(t), χ(t), λ(t), Φ(t), E(t))
-- Valide(A,t) ⟺ Coût(A,t) ≤ E(t) ∧ χ(t) = 1 ∧ Σ(t) ≥ ε
-- Σ(t) < ε → incohérence (hallucinations, contradictions)
-- V(t) = Éval(Σ(t), χ(t), λ(t), Φ(t), E(t)), V(t) < Seuil → Alerte
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : M_obs(t) = F(Σ(t), χ(t), λ(t), Φ(t), E(t)) — carte des dépendances critiques du moteur Obsidia. Le moteur est dynamique et contextuel. Σ(t) = cohérence interne [0,1]. χ(t) = variable de garde/intégrité. λ(t) = calibrateur temporel. Φ(t) = structure du sens. E(t) = énergie cognitive disponible. Validité : Valide(A,t) ⟺ Coût(A,t) ≤ E(t) ∧ χ(t)=1 ∧ Σ(t)≥ε. Moteur Obsidia = Orchestration(Mémoire, Sémantique, Symbolique, Mathématiques). Moteur Obsidia ∩ LLM = ∅.
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Sigma_t;lambda_t;chi_t;E_t;Phi_t
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : OBSIDURE;KERNEL_X108;MATH_RESEARCH
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : définition formelle de F (fonction d'orchestration) | définition de χ(t) — variable de garde/intégrité | seuil ε pour Σ(t) | relation avec M_obs(t) et le kernel X108 (M_obs ≠ kernel)
- **source_declaree** : algo protocole ect math formalisation obsidure .txt (2026-06-25) — lignes 3291-3303 (Carte P36 du framework Gamma)
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : P36
- **implementation_lean** : NON
- **consommateurs_declares** : OBSIDURE;OBSIDURE;KERNEL_X108;MATH_RESEARCH
- **niveau_preuve** : SYMBOLIQUE_SANS_PREUVE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. M_obs(t) est le moteur Obsidia principal — carte des 5 dépendances critiques. ATTENTION : la notation P36 ici (carte Gamma) est DIFFÉRENTE de P36 quintuplet canonique du kernel X108. Ces deux systèmes de numérotation coexistent. M_obs(t) appartient au framework Obsidure/Gamma, pas au kernel X108 scellé.
