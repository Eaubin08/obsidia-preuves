# Geometrie_Theories — Géométrie de l'Espace des Théories — Distance dΘ, Potentiel U, Courbure κ

- **type** : structure
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- dΘ(θ₁,θ₂) = dΩ(JΘ(θ₁), JΘ(θ₂))
-- dΩ = βI·dI(I₁,I₂) + βm·dm(m₁,m₂)
-- dI = distance de Hamming
-- U(θ) = ℓ(JΘ(θ))
-- δ(θ) = U(θ) = distance à la stabilité
-- Θ₀ = {θ : δ(θ) = 0}
-- κ(θₐ,θᵦ,θ_c) = dΘ(θₐ,θᵦ) + dΘ(θᵦ,θ_c) - dΘ(θₐ,θ_c)
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Structure géométrique sur Θ. Distance : dΘ(θ₁,θ₂) = dΩ(JΘ(θ₁),JΘ(θ₂)) où dΩ = βI·dI + βm·dm (dI = distance de Hamming sur invariants, dm = distance pondérée sur métriques). Potentiel : U(θ) = ℓ(JΘ(θ)) = instabilité projetée. Distance à la stabilité : δ(θ) = ℓ(JΘ(θ)) = U(θ). Espace stable : Θ₀ = {θ : δ(θ)=0} = théories à instabilité nulle. Courbure locale : κ(θₐ,θᵦ,θ_c) = dab + dbc - dac (κ≈0 linéaire, κ>0 courbure positive, κ<0 raccourci).
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Architecture_L_Theta_Omega;Renormalisation_Theories;Stratification_Gouvernee
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : MATH_RESEARCH;OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : valeurs βI, βm | preuve que dΘ est bien une distance (triangle ?)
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
- **notes** : PROVISIONAL. Géométrie sur l'espace des théories. La courbure κ mesure si le chemin entre théories est direct ou dévié. U(θ) = potentiel = à minimiser. Θ₀ = ensemble des théories stables.
