# Cout_Canonique_P161 — Coût Canonique P161 — Formule Fermée V5

- **type** : algorithm
- **status_index** : CANONICAL_CANDIDATE
- **groupe** : CANDIDAT_CANONIQUE_NON_DEMONTRE
- **expression_formelle_index** :
```
-- V5 formule fermée (testable) :
-- Coût(A,t) = κ(A) · (1+‖Ṁ(t)‖) · q(U(t)) / Rc(t)
-- où :
--   κ(A) ≥ 0 : complexité intrinsèque de l'action
--   ‖Ṁ(t)‖ = a(1-Σ(t)) + bλ(t) + c‖U(t)‖  (a,b,c > 0)
--   q(U) = 1 + γ‖U‖  avec ‖U‖ = s + u + (1-c_user)
--   Rc(t) > 0 : capacité disponible
-- Θ(t,x) = m(x,t) / (k·q(U(t)))  (seuil admissible)
-- P161 GATE :
--   Coût(A,t) ≤ Θ → EXEC
--   Coût(A,t) > Θ et x ∉ ∂D → PROTO (fractionnement/report)
--   Coût(A,t) > Θ et x ∈ ∂D → BLOCK (inadmissible)
-- Python: def cost(action, state): return KAPPA[action]*(1+dotM(state))*qU(state.U)/state.Rc
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Formule fermée canonique du coût P161 (V5, version définitive testable). Coût(A,t) = κ(A) · (1+‖Ṁ(t)‖) · q(U(t)) / Rc(t). Variables : κ(A) = complexité intrinsèque de l'action (table ou fonction), ‖Ṁ(t)‖ = a·(1-Σ) + b·λ + c·‖U‖ = instabilité cognitive, q(U) = 1+γ·‖U‖ = facteur de prudence contextuel, Rc(t) = capacité disponible. Propriétés : Rc↓ ⇒ coût↑, ‖Ṁ‖↑ ⇒ coût↑, q(U)↑ ⇒ coût↑. P161 GATE Python : EXEC si Coût ≤ Θ, PROTO si hors bornes, BLOCK si sur ∂D.
- **signature_lean** :
```
-- def kappa : Action → Float  -- complexité intrinsèque
-- def dot_m (x : StateCore) : Float :=
--   A*(1-x.sigma) + B*x.lambda_ + C*(qU x.U - 1)
-- def cost (a : Action) (x : StateCore) : Float :=
--   kappa a * (1 + dot_m x) * qU x.U / x.Rc
-- theorem cost_positive (a : Action) (x : StateCore) (hRc : x.Rc > 0) : cost a x > 0
```
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Chantier_M4_P161;Dynamique_Sigma;Marge_Securite_m;Rythme_Decisionnel;Espace_Etat_Obsidia
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : MATH_RESEARCH;OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : valeurs des paramètres a, b, c, γ, k (calibration empirique) | table κ(A) pour les types d'actions (comment mesurer la complexité ?) | preuve de monotonie : κ(A) ≥ 0 et Rc > 0 → coût > 0 | forme de f définitive (la formule V5 est-elle la forme canonique finale ?)
- **source_declaree** : algo protocole ect math formalisation obsidure .txt (2026-06-25) — lignes 25902-25929, 27215
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : P161
- **implementation_lean** : OUI
- **consommateurs_declares** : OBSIDURE;MATH_RESEARCH;OBSIDURE
- **niveau_preuve** : SIGNATURE_LEAN_CANDIDATE_NON_COMPILEE
- **utilisable_preuve** : False
- **notes** : CANONICAL_CANDIDATE. Coût_Canonique_P161 = formule fermée issue de V5. Toutes les variables sont définies et liées : κ (table actions), ‖Ṁ‖ = couplage Σ/λ/U (Lemme L2), q(U) = facteur humain. La formule est testable sur des données numériques (cf. Test A avec Σ=0.98, λ=0.2, etc.). Implémentation Python fournie (fonction cost). Lean-candidat : cost_positive. Cette formule ferme la chaîne D ⇒ Σ ⇒ Φ ⇒ P161 en donnant à P161 une forme calculable.
