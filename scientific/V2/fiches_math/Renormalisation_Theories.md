# Renormalisation_Theories — Renormalisation des Théories — RΘ = G ∘ JΘ ∘ TΘ

- **type** : algorithm
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- RΘ = G ∘ JΘ ∘ TΘ : Θ → Θ
-- TΘ : Θ → Θ  (génération)
-- JΘ : Θ → Ω  (projection)
-- G : Ω → Ω   (gouvernance)
-- ℓ(RΘ(ω)) ≤ ℓ(ω)
-- Points fixes : {θ* : RΘ(θ*) = θ*}
-- Semi-groupe : RΘ^(m+n) = RΘ^m ∘ RΘ^n
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Opérateur de renormalisation sur l'espace des théories : RΘ = G ∘ JΘ ∘ TΘ. Composition : TΘ:Θ→Θ (génération/transformation de théories), JΘ:Θ→Ω (projection vers l'espace des invariants), G:Ω→Ω (gouvernance — filtre et retour). Dynamique : ωₙ₊₁ = RΘ(ωₙ) avec ℓ(ωₙ₊₁) ≤ ℓ(ωₙ). Points fixes : RΘ(θ*)=θ* = théories stables. Propriété semi-groupe : RΘ^(m+n) = RΘ^m ∘ RΘ^n.
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Architecture_L_Theta_Omega;Espace_Invariants_Omega;Bassins_Attraction_Theories
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : MATH_RESEARCH;OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : définition concrète de TΘ | définition de G (la gouvernance sur Ω) | preuve de la propriété semi-groupe
- **source_declaree** : algo protocole ect math formalisation obsidure .txt — lignes 42800-43800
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
- **notes** : PROVISIONAL. Analogie avec le groupe de renormalisation en physique. RΘ = le filtre de gouvernance appliqué répétitivement aux théories candidates. Points fixes = théories stables sous gouvernance.
