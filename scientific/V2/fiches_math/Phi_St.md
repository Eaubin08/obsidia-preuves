# Phi_St — Transformation admissible Φ(S_t)

- **type** : function
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- Φ : State → State (ou Nat → Nat dans la sandbox)
axiom Phi_St : Float → Float -- HYPOTHESE_TEMPORAIRE
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Φ(S_t) = transformation appliquée à l'état S_t. Apparaît dans S_{t+1} = S_t + Λ(t,S_t)·Φ(S_t). Lié à la Φ de P36 (fonction de transition).
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : S;Phi_St
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : KERNEL_X108;LEAN_TLA_PROOF;OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : formule explicite de Φ non fournie dans les sources | lien avec step : Nat → Nat de DomainState à confirmer
- **source_declaree** : CONVERSATION_PARTIE_2 (2026-06-25) — Section 3
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : P100;P36
- **implementation_lean** : NON
- **consommateurs_declares** : OBSIDURE;KERNEL_X108;LEAN_TLA_PROOF;OBSIDURE
- **niveau_preuve** : SYMBOLIQUE_SANS_PREUVE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. Lié à la Φ de P36/P100 mais formule non précisée. À ne pas confondre avec la preuve de P100 : lyapunov_non_growth utilise step (Nat→Nat) comme proxy de Φ.
