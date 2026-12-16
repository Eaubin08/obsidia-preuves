# LOI_COUT_CAUSAL — Loi du Coût Causal

- **type** : law
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- LOI_COUT_CAUSAL : axiome conceptuel
-- Coût(agir) ≠ 0
-- Coût(ne_pas_agir) ≠ 0
-- HOLD = stratégie active de stabilisation
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Toute information reçue modifie le champ décisionnel. Toute action produit un coût direct et différé. Toute inaction produit un coût latent. Toute temporisation consciente doit être évaluée comme une stratégie active de stabilisation. HOLD ≠ absence d'action — HOLD est une action de stabilisation temporelle.
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : risk_score;irreversibility_cost;latency_cost
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : KERNEL_X108;THERMO_PATH_ENGINE;OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : mesure formelle du Coût(agir) | mesure formelle du Coût(ne_pas_agir) | fonction de comparaison des coûts
- **source_declaree** : CONVERSATION_PARTIE_2 (2026-06-25) — Section 5 'Coût action/inaction'
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : P100;P107
- **implementation_lean** : NON
- **consommateurs_declares** : OBSIDURE;KERNEL_X108;THERMO_PATH_ENGINE;OBSIDURE
- **niveau_preuve** : SYMBOLIQUE_SANS_PREUVE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. Cette loi justifie HOLD comme action positive et enrichit P107/P100. Ne pas axiomatiser avant d'avoir défini les métriques de coût (CostVector).
