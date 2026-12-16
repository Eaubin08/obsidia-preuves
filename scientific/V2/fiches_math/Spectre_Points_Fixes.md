# Spectre_Points_Fixes — Spectre des Points Fixes — Analyse Linéaire M = ∂RΘ/∂ω

- **type** : theorem
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- ω* point fixe : RΘ(ω*) = ω*
-- M = ∂RΘ/∂ω|_{ω*}  (Jacobien de linéarisation)
-- RΘ(ω* + ε) ≈ ω* + Mε
-- Spectre de M : {λᵢ = valeurs propres de M}
-- |λᵢ| < 1 ∀i ⟹ ω* stable
-- |λᵢ| = 1 ⟹ ω* critique
-- |λᵢ| > 1 ⟹ ω* instable
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Analyse spectrale de la stabilité des points fixes de RΘ. Linéarisation : RΘ(ω* + ε) = ω* + Mε où M = ∂RΘ/∂ω|ω* (Jacobien). Critères spectraux : |λᵢ| < 1 ⟹ stable (attracteur), |λᵢ| = 1 ⟹ critique (frontière de bassin), |λᵢ| > 1 ⟹ instable (répulseur). Théorèmes T3-T5 sur la convergence reposent sur ce spectre. La stabilité de Ω₀ se prouve par |λᵢ(M)| < 1 ∀i.
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Bassins_Attraction_Theories;Renormalisation_Theories;Theoremes_Stabilite_Formels
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : MATH_RESEARCH;OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : forme concrète de RΘ pour calculer M | preuve que Ω₀ est stable (|λᵢ| < 1)
- **source_declaree** : algo protocole ect math formalisation obsidure .txt — lignes 43800-44500
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : NON_FOURNI_PAR_SOURCE
- **implementation_lean** : NON
- **consommateurs_declares** : AUCUN;MATH_RESEARCH;OBSIDURE
- **niveau_preuve** : SYMBOLIQUE_SANS_PREUVE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. Analyse spectrale standard appliquée à RΘ. Permet de classifier les points fixes : stable / critique / instable. Fondement théorique pour T2 (convergence).
