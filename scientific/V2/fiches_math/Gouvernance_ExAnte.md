# Gouvernance_ExAnte — Gouvernance Ex-Ante — execute(a) ⟹ govern(a) ∧ valid(a)

- **type** : protocol
- **status_index** : CANONICAL_CANDIDATE
- **groupe** : CANDIDAT_CANONIQUE_NON_DEMONTRE
- **expression_formelle_index** :
```
-- execute(a) ⟹ govern(a) ∧ valid(a)
-- govern(a) ↔ I(s) ∧ elapsed ≥ τ ∧ consensus ≠ BLOCK
-- valid(a) ↔ Coût(a,t) ≤ Θ(t,x)
-- execute(a) ∧ ¬govern(a) = IMPOSSIBLE
-- Pipeline : PROPOSE → govern → valid → ACT
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Principe de gouvernance ex-ante : toute action doit être gouvernée AVANT d'être exécutée. Formellement : execute(a) ⟹ govern(a) ∧ valid(a). govern(a) = passage par le filtre gouvernemental (invariants + τ + consensus). valid(a) = a ∈ A_adm(t). Contrôle avant exécution — pas de rollback possible. Opposé à la gouvernance ex-post (audit après coup). C'est le principe fondateur du pipeline PROPOSE→HOLD→VERIFY→ACT.
- **signature_lean** :
```
-- theorem ex_ante (a : Action) (s : State) :
--   execute a s → govern a s ∧ admissible a s
```
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Proof_of_Governance_Formel;Chaine_Causale_Complete;Quintuplet_Formel_O
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : KERNEL_X108;OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : NON_FOURNI_PAR_SOURCE
- **source_declaree** : algo protocole ect math formalisation obsidure .txt — lignes 43800-44500
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : NON_FOURNI_PAR_SOURCE
- **implementation_lean** : OUI
- **consommateurs_declares** : OBSIDURE;KERNEL_X108;OBSIDURE
- **niveau_preuve** : SIGNATURE_LEAN_CANDIDATE_NON_COMPILEE
- **utilisable_preuve** : False
- **notes** : CANONICAL_CANDIDATE. Gouvernance ex-ante = principe fondateur d'Obsidia. Différencie Obsidia de tous les systèmes de contrôle ex-post (audit, rollback). Lean-candidat : ex_ante theorem — fort lien avec X108_no_act_before_tau.
