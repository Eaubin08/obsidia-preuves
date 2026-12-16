# Coherence_phase — Cohérence de phase — métrique C

- **type** : formula
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- Coherence : (List Float) → Float
-- C(phases) = (1/N) * |Σ e^{i*φ_k}| pour φ_k dans phases
-- ∈ [0, 1]
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : C = (1/N)|Σ_{k=1}^N e^{iφ_k}| — métrique de cohérence de phase, valeurs ∈ [0,1]. C=1 = cohérence parfaite (tous les flux en phase). C=0 = chaos total. KPI principal de la machine cosmique. Énergie utile ∝ cohérence de phase.
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Coherence_C
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : COSMOS_THERMO;MATH_RESEARCH
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : type Phase (Float en radians) | implémentation du module complexe dans la sandbox | lien avec λ(t) comme calibrateur de la cohérence
- **source_declaree** : algo protocole ect math formalisation obsidure .txt (2026-06-25) — lignes 1244-1260
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : NON_FOURNI_PAR_SOURCE
- **implementation_lean** : NON
- **consommateurs_declares** : AUCUN;COSMOS_THERMO;MATH_RESEARCH
- **niveau_preuve** : SYMBOLIQUE_SANS_PREUVE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. Formule mathématique classique (cohérence de phase / paramètre d'ordre de Kuramoto). Dans le contexte Obsidia : mesure la synchronisation des X-polymorphiques. Usage : recherche thermo/cosmos, proto Comos-Link.
