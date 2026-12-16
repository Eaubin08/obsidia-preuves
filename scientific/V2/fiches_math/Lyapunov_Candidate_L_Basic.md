# Lyapunov_Candidate_L_Basic — Lyapunov Candidate L(s) — Forme de Base 5 Termes

- **type** : law
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- L(s) = α·ΔE(s) + β·Vinst(s) + γ·ΔC(s) + δ·(irr(s)·Δτ(s)) + κ·I_control(s)
-- ΔE(s) = max(0, E_out - E_in)
-- Vinst(s) = instabilité instantanée
-- ΔC(s) = max(0, C* - coh(s)), C* = 0.6
-- Δτ(s) = max(0, τ - elapsed)
-- irr(s) ∈ {0,1} (flag irréversibilité)
-- I_control(s) = 1_{control_flag ≠ OK}
-- Lemme A : L(s) ≥ 0
-- Lemme B : L(s) = 0 ↔ s stable
-- Lemme C (objectif) : L(Φ(s)) ≤ L(s)
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Fonction de Lyapunov candidate de base : L(s) = α·ΔE + β·Vinst + γ·ΔC + δ·(irr·Δτ) + κ·I_control. Termes : ΔE = déséquilibre énergétique, Vinst = instabilité instantanée, ΔC = dette de cohérence (max(0, C*-coh(s)) avec C*=0.6), Δτ = dérive temporelle (pondérée par irr = flag irréversibilité), I_control = indicateur contrôle (1 si control_flag≠OK). Lemmes A/B/C : A) L(s) ≥ 0 toujours, B) L(s) = 0 ⟺ état stable, C) L(Φ(s)) ≤ L(s) (à prouver).
- **signature_lean** :
```
-- def L (s : StateCore) : Float :=
--   alpha * deltaE s + beta * Vinst s + gamma * deltaC s
--   + delta * (irr s * deltaTau s) + kappa * I_control s
-- theorem lemmaA (s : StateCore) : L s ≥ 0
-- theorem lemmaB (s : StateCore) : L s = 0 ↔ stable s
```
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Systeme_Dynamique_S_Phi_V;Lyapunov_Complet_5termes;Cout_Canonique_P161
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : MATH_RESEARCH;OBSIDURE;LEAN_TLA_PROOF
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : valeurs α, β, γ, δ, κ | définition formelle de Vinst | preuve du Lemme C (P107)
- **source_declaree** : algo protocole ect math formalisation obsidure .txt — lignes 35000-35865
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : Lyapunov_Complet_5termes;P107
- **implementation_lean** : OUI
- **consommateurs_declares** : AUCUN;MATH_RESEARCH;OBSIDURE;LEAN_TLA_PROOF
- **niveau_preuve** : SIGNATURE_LEAN_CANDIDATE_NON_COMPILEE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. Forme de base de L — précède Lyapunov_Complet_5termes (version avec poids wE/wC/wV/wτ/wF). Lemme C est l'objectif central = P107 (À_PROUVER). Lemmes A et B sont accessibles en Lean.
