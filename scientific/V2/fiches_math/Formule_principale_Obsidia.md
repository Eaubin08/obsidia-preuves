# Formule_principale_Obsidia — Formule principale Obsidia — équation d'état

- **type** : formula
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- S : State (Float dans la sandbox)
-- Λ(t,S_t) : tension contextuelle-temporelle
-- Φ(S_t) : transformation admissible
-- S_{t+1} = S_t + Λ(t,S_t) * Φ(S_t)
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : S_{t+1} = S_t + Λ(t,S_t)·Φ(S_t) — équation de transition de l'état moteur. Δ_Obsidia(S_t) = Λ(t,S_t)·Φ(S_t) est le delta d'état. Variante : Δ_Obsidia(S_t) = λ(t)·Φ(S_t).
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : S;lambda_t;Lambda_tSt;Phi_St
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : KERNEL_X108;THERMO_PATH_ENGINE;OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : définition formelle de Λ(t,S_t) | définition formelle de Φ(S_t) | type de State dans la sandbox périphérique
- **source_declaree** : CONVERSATION_PARTIE_2 (2026-06-25) — Section 3 'Formulations math importantes'
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : NON_FOURNI_PAR_SOURCE
- **implementation_lean** : NON
- **consommateurs_declares** : OBSIDURE;KERNEL_X108;THERMO_PATH_ENGINE;OBSIDURE
- **niveau_preuve** : SYMBOLIQUE_SANS_PREUVE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL — ne pas brancher directement au kernel tant que Λ et Φ ne sont pas calibrés. Statut explicite dans la conversation : PROVISIONAL_METRICS / NEEDS_DOMAIN_CALIBRATION.
