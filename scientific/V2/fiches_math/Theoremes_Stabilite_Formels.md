# Theoremes_Stabilite_Formels — Théorèmes de Stabilité Formels T1-T6

- **type** : theorem
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- T1 : (∀i,s : Iᵢ(s)=1) ∧ causal ∧ (L(Φ(s))≤L(s)) ⟹ stable
-- T2 : (∀s≠s* : L(Φ(s)) < L(s)) ⟹ ∃s* : Φ(s*)=s*
-- T3 : ∃i : Iᵢ(s)=0 ⟹ action rejetée
-- T4 : ∃ agent : decision=BLOCK ⟹ consensus=BLOCK
-- T5 : ∀ transitions : ΔE=0 ⟹ I_total conservée
-- T6 : L(s) ≤ 0 ∀s ⟹ stabilité globale
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Six théorèmes formels sur la stabilité d'Obsidia : T1 = Stabilité structurelle (invariants satisfaits + causalité + L décroissante ⟹ stable), T2 = Convergence vers point fixe (L strictement décroissante ⟹ ∃s* tel que Φ(s*)=s*), T3 = Filtrage invariant (violation Iᵢ ⟹ rejet de l'action), T4 = Robustesse consensus (∃ agent BLOCK ⟹ BLOCK global), T5 = Conservation informationnelle (ΔE=0 pour toutes transitions ⟹ conservation), T6 = Stabilité Lyapunov globale (L≤0 partout ⟹ stabilité globale).
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Quintuplet_Formel_O;Lyapunov_Complet_5termes;Espace_Invariants_Omega
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : MATH_RESEARCH;OBSIDURE;LEAN_TLA_PROOF
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : preuve de T2 (convergence) dépend de L strictement décroissante | T4 déjà couvert par Consensus.lean — vérifier alignement | T5 : définition formelle de conservation
- **source_declaree** : algo protocole ect math formalisation obsidure .txt — lignes 40014-40800
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : P107
- **implementation_lean** : NON
- **consommateurs_declares** : AUCUN;MATH_RESEARCH;OBSIDURE;LEAN_TLA_PROOF
- **niveau_preuve** : SYMBOLIQUE_SANS_PREUVE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. T1-T6 sont des énoncés formels — pas des preuves Lean compilées. T4 a un analogue dans Consensus.lean (aggregate4_fail_closed). T2 est la convergence vers point fixe (dépend de P107). Statut : énoncés à formaliser, pas des théorèmes prouvés.
