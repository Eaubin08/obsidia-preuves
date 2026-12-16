# Bassins_Attraction_Theories — Bassins d'Attraction des Théories — B(ω*) = préimage sous RΘ

- **type** : structure
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- B(ω*) = {ω₀ : lim_{n→∞} RΘⁿ(ω₀) = ω*}
-- Partition : Ω = ⋃ᵢ B(ωᵢ*), B(ωᵢ*)∩B(ωⱼ*)=∅
-- BΘ(θ*) = JΘ⁻¹(B(JΘ(θ*)))
-- Frontières : {ω : ℓ(ω) = c} ou {ω : |λᵢ(RΘ)| = 1}
-- B(Ω₀) = bassin de l'attracteur stable
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Structure des bassins d'attraction dans l'espace Ω/Θ. B(ω*) = {ω₀ ∈ Ω | lim_{n→∞} RΘⁿ(ω₀) = ω*} = ensemble des conditions initiales convergeant vers ω*. Partition : Ω = ⋃ B(ωᵢ*) avec B(ωᵢ*) ∩ B(ωⱼ*) = ∅. Frontières des bassins : ℓ(ω) = constante ou |λᵢ| = 1 (spectre critique). BΘ(θ*) = préimage de B(ω*) sous JΘ. Le bassin de Ω₀ = attracteur cible correspond aux théories gouvernées stables.
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Renormalisation_Theories;Espace_Invariants_Omega;Spectre_Points_Fixes
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : MATH_RESEARCH;OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : existence et unicité de l'attracteur Ω₀ | calcul des frontières de bassins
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
- **notes** : PROVISIONAL. Bassins d'attraction = régions de l'espace des invariants qui convergent vers un même point fixe. B(Ω₀) est le bassin cible. Frontières = zones critiques (spectre unitaire).
