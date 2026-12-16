# PathAdmission — PathAdmission — décision d'existence d'un chemin

- **type** : enum
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
inductive PathAdmission where
  | ADMIT_PATH
  | REFUSE_PATH
  | ESCALATE_DELIBERATION
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Sortie du Gardien Amont : ADMIT_PATH / REFUSE_PATH / ESCALATE_DELIBERATION. Détermine si un chemin d'action peut exister — couche pré-cognitive, avant cognition, avant optimisation, avant décision.
- **signature_lean** :
```
inductive PathAdmission where
  | ADMIT_PATH
  | REFUSE_PATH
  | ESCALATE_DELIBERATION
```
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : IR;CIZ;DTSG
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : KERNEL_X108;LEAN_TLA_PROOF;THERMO_PATH_ENGINE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : type PathContext complet | formules des 3 métriques IR/CIZ/ΔTSG
- **source_declaree** : CONVERSATION_PARTIE_2 (2026-06-25) — Section A Gardien Amont
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : NON_FOURNI_PAR_SOURCE
- **implementation_lean** : OUI
- **consommateurs_declares** : OBSIDURE;KERNEL_X108;LEAN_TLA_PROOF;THERMO_PATH_ENGINE
- **niveau_preuve** : SIGNATURE_LEAN_CANDIDATE_NON_COMPILEE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. Lié à TP-01 Faithful Path Existence. Le Gardien Amont élimine, il ne raisonne pas. Ne jamais rendre la PathAdmission souveraine — X108 reste l'autorité finale.
