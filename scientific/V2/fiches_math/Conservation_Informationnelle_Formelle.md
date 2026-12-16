# Conservation_Informationnelle_Formelle — Conservation Informationnelle Formelle — I_total = I_structure + I_dissipée

- **type** : law
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- I(ω) = wE·ΔE + wC·ΔC + wV·Vinst + wτ·Δτ + wF·F
-- I_total = I_structure + I_dissipée
-- dI/dt ≤ 0
-- dθ/dt = -∇Θ·I(θ)
-- Propriété : ΔI_dissipée ≥ 0 (dissipation non négative)
-- Analogue : I_structure ~ énergie libre, I_dissipée ~ chaleur
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Loi de conservation informationnelle formelle étendue. I(ω) = wE·ΔE + wC·ΔC + wV·Vinst + wτ·Δτ + wF·F = mesure d'information instable. Décomposition : I_total = I_structure + I_dissipée. dI/dt ≤ 0 (l'information instable décroît). dθ/dt = -∇Θ·I(θ) (gradient sur l'information). Propriété : filtrage par gouvernance ⇒ dissipation d'information instable. Analogue à la thermodynamique : I_dissipée = chaleur rejetée, I_structure = énergie libre.
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Conservation_Informationnelle_Basic;Lyapunov_Complet_5termes;Espace_Invariants_Omega
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : MATH_RESEARCH;OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : distinction formelle I_structure vs I_dissipée | valeurs wE, wC, wV, wτ, wF
- **source_declaree** : algo protocole ect math formalisation obsidure .txt — lignes 43800-44500
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : Conservation_Informationnelle_Basic
- **implementation_lean** : NON
- **consommateurs_declares** : AUCUN;MATH_RESEARCH;OBSIDURE
- **niveau_preuve** : SYMBOLIQUE_SANS_PREUVE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. Extension formelle de Conservation_Informationnelle_Basic. Forme I(ω) = identique à ℓ(ω) de l'espace des invariants — confirme le lien Lyapunov/information.
