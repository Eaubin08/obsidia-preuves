# Local_update — Local update — Deep Delta Learning

- **type** : formula
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- X : local state (Float)
-- β : gate local
-- k : direction locale
-- X_{t+1} = X_t + β(X_t) * k(X_t)
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : X_{t+1} = X_t + β(X_t)·k(X_t) — mise à jour locale. β(X_t) = gate local / pondération. k(X_t) = direction ou vitesse locale d'ajustement.
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : beta_Xt;k_Xt
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : MATH_RESEARCH;THERMO_PATH_ENGINE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : définition de β(X_t) — gate local | définition de k(X_t) — direction locale
- **source_declaree** : CONVERSATION_PARTIE_2 (2026-06-25) — Section 3
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : NON_FOURNI_PAR_SOURCE
- **implementation_lean** : NON
- **consommateurs_declares** : AUCUN;MATH_RESEARCH;THERMO_PATH_ENGINE
- **niveau_preuve** : SYMBOLIQUE_SANS_PREUVE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL_METRICS — à ne pas brancher directement au kernel. Usage : recherche math / moteur exploratoire.
