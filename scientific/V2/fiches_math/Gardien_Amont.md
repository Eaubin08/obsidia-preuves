# Gardien_Amont — Métriques du Gardien Amont — IR, CIZ, ΔTSG

- **type** : metrics_triple
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- PathContext C
-- IR(C) : Float -- irréversibilité
-- CIZ(C) : Float -- conflit récurrent
-- ΔTSG(C) : Float -- variation tension structurelle
-- ADMIT_PATH ssi IR(C)=0 ∧ CIZ(C)=0 ∧ ΔTSG(C)<0
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Trois métriques de vérification pré-cognitive : IR(C) = irréversibilité du chemin. CIZ(C) = conflit structurel récurrent. ΔTSG(C) = variation de tension structurelle globale. Condition d'admission : IR(C)=0 ∧ CIZ(C)=0 ∧ ΔTSG(C)<0.
- **signature_lean** :
```
axiom IR : PathContext → Float
axiom CIZ : PathContext → Float
axiom DTSG : PathContext → Float
```
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : IR;CIZ;DTSG
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : KERNEL_X108;THERMO_PATH_ENGINE;LEAN_TLA_PROOF
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : type PathContext — non défini dans les sources | formule de mesure de IR(C) | formule de mesure de CIZ(C) | formule de mesure de ΔTSG(C)
- **source_declaree** : CONVERSATION_PARTIE_2 (2026-06-25) — Section 3 et Section A
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : NON_FOURNI_PAR_SOURCE
- **implementation_lean** : OUI
- **consommateurs_declares** : OBSIDURE;KERNEL_X108;THERMO_PATH_ENGINE;LEAN_TLA_PROOF
- **niveau_preuve** : SIGNATURE_LEAN_CANDIDATE_NON_COMPILEE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. Ces métriques correspondent à TP-01 (Faithful Path Existence) dans FILE_DE_PREUVE.md. À ne pas confondre avec les métriques kernel scellées. Statut dans la conversation : PROVISIONAL_METRICS / NEEDS_DOMAIN_CALIBRATION.
