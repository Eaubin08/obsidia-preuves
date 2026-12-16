# Lean_Pack_P161 — Lean Pack P161 — Micro-Théorèmes LP-0 à LP-7

- **type** : theorem
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- LP-0 : ∀ a x, x.Rc > 0 → cost a x > 0
-- LP-1 : is_boundary x → decision = BLOCK
-- LP-2 : drift_type x = D1 → ∃ k, fractioned_action_admissible x k
-- LP-3 : sigma1 > sigma2 → cost a t sigma1 < cost a t sigma2
-- LP-4 : ∀ policy, repeatedly_chooses_inadmissible policy → eventually_exits_domain policy
-- LP-5 : m x ≤ m_crit → cost a x ≥ cost_boundary_min
-- LP-6 : decision = HOLD → m (next_state x) ≥ m x
-- LP-7 : m x > 0 → x.Rc > 0 → theta x > 0
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Ensemble de 8 micro-théorèmes Lean candidats pour formaliser P161. LP-0 : cost_positive (coût > 0 si Rc > 0). LP-1 : forte_boundary (m ≤ m_crit ⇒ BLOCK). LP-2 : soft_fraction (D1 ⇒ action fractionnée admissible). LP-3 : sigma_monotone (Σ↑ ⇒ coût↓). LP-4 : forced_action_causes_drift (action forcée hors A_adm ⇒ dérive à terme). LP-5 : cost_increases_at_boundary. LP-6 : hold_preserves_domain. LP-7 : theta_above_zero (Θ > 0 si m > 0 et Rc > 0).
- **signature_lean** :
```
-- theorem LP0_cost_positive (a : Action) (x : StateCore) (h : x.Rc > 0) : cost a x > 0
-- theorem LP1_forte_boundary (x : StateCore) (h : is_boundary x) : decision x = BLOCK
-- theorem LP3_sigma_monotone (s1 s2 : Float) (h : s1 > s2) (a : Action) (t : Time) : cost a t s1 < cost a t s2
```
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Cout_Canonique_P161;Marge_Securite_m;M1_Sigma_Proprietes_Formelles
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : LEAN_TLA_PROOF;OBSIDURE;MATH_RESEARCH
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : stabilisation de la formule Coût V5 avant de fixer LP-0 | définition formelle de fractioned_action pour LP-2
- **source_declaree** : algo protocole ect math formalisation obsidure .txt — lignes 32000-34000
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : P161
- **implementation_lean** : OUI
- **consommateurs_declares** : AUCUN;LEAN_TLA_PROOF;OBSIDURE;MATH_RESEARCH
- **niveau_preuve** : SIGNATURE_LEAN_CANDIDATE_NON_COMPILEE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. LP-0 à LP-7 sont des micro-théorèmes candidats Lean, non encore rédigés en .lean. Priorité : LP-0 (cost_positive), LP-3 (sigma_monotone), LP-7 (theta_above_zero). LP-4 est le plus ambitieux (politique répétitive ⇒ sortie de domaine). Ne pas confondre avec les 57 preuves scellées du kernel.
