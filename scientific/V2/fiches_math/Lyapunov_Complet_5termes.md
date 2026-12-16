# Lyapunov_Complet_5termes — Lyapunov Complet 5 Termes — L = wE·ΔE + wC·ΔC + wV·Vinst + wτ·Δτ + wF·F

- **type** : law
- **status_index** : CANONICAL_CANDIDATE
- **groupe** : CANDIDAT_CANONIQUE_NON_DEMONTRE
- **expression_formelle_index** :
```
-- L(s) = wE·ΔE(s) + wC·ΔC(s) + wV·Vinst(s) + wτ·Δτ(s) + wF·F(s)
-- ΔE(s) = max(0, E_out(s) - E_in(s))
-- ΔC(s) = max(0, C* - coh(s)), C* = 0.6
-- Vinst(s) = nombre violations actives / instabilité
-- Δτ(s) = max(0, τ - elapsed(s))
-- F(s) = 1_{control_flag(s) ≠ OK}
-- Propriété : L(Φ(s)) ≤ L(s) ∀ s ∈ S
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Fonction de Lyapunov complète à 5 termes : L(s) = wE·ΔE(s) + wC·ΔC(s) + wV·Vinst(s) + wτ·Δτ(s) + wF·F(s). Détail : ΔE = max(0, E_out - E_in) (déséquilibre énergétique), ΔC = max(0, C* - coh(s)) avec C*=0.6 (dette cohérence), Vinst = instabilité instantanée (violations actives), Δτ = max(0, τ - elapsed) (dérive temporelle), F = 1_{control_flag ≠ OK} (flag de contrôle). Propriété centrale : L(Φ(s)) ≤ L(s). Version définitive — remplace la forme de base à 5 termes avec pondération α/β/γ/δ/κ.
- **signature_lean** :
```
-- def L (s : State) : Float :=
--   wE * max 0 (s.E_out - s.E_in)
--   + wC * max 0 (C_STAR - s.coh)
--   + wV * s.Vinst
--   + wTau * max 0 (s.tau - s.elapsed)
--   + wF * if s.control_flag ≠ OK then 1 else 0
-- theorem L_nonneg (s : State) : L s ≥ 0
-- theorem L_phi_dissipative (s : State) : L (Phi s) ≤ L s
```
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Lyapunov_Candidate_L_Basic;Quintuplet_Formel_O;Theoremes_Stabilite_Formels
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : MATH_RESEARCH;OBSIDURE;LEAN_TLA_PROOF
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : valeurs wE, wC, wV, wτ, wF | preuve de L_phi_dissipative (= P107) | définition formelle de Vinst
- **source_declaree** : algo protocole ect math formalisation obsidure .txt — lignes 40014-41500
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : P107
- **implementation_lean** : OUI
- **consommateurs_declares** : OBSIDURE;MATH_RESEARCH;OBSIDURE;LEAN_TLA_PROOF
- **niveau_preuve** : SIGNATURE_LEAN_CANDIDATE_NON_COMPILEE
- **utilisable_preuve** : False
- **notes** : CANONICAL_CANDIDATE. Version complète et définitive de la fonction de Lyapunov. La propriété L(Φ(s))≤L(s) est l'objectif P107 (À_PROUVER). Tous les théorèmes T1-T6 reposent sur cette définition.
