# Maturite_Cognitive_Metriques — Maturité Cognitive — Métriques taux_stabilité, HOLD_ratio, time_to_stable

- **type** : algorithm
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- taux_stabilité = stable_events / total_events
-- HOLD_ratio = HOLD_count / (HOLD_count + ACT_count)
-- time_to_stable = avg(t_stable - t_start)
-- contradictions_supportées = max_contradictions avant BLOCK
-- Système mature : HOLD_ratio > 0.6, taux_stabilité > 0.8
-- Système immature : HOLD_ratio < 0.3, ACT_count >> HOLD_count
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Ensemble de métriques pour mesurer la maturité cognitive d'un système décisionnel. taux_stabilité = stable_events / total_events. time_to_stable = temps moyen pour atteindre un état stable. HOLD_ratio = HOLD / (HOLD + ACT). contradictions_supportées = nombre de contradictions absorbées avant blocage. Système mature : HOLD fréquent, ACT rare mais stable, taux_stabilité élevé. Système immature : ACT fréquent, instabilité haute, HOLD_ratio bas.
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : IST_Indice_Stabilite_Trajectoire;Valeur_Cognitive_Vc
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : OBSIDURE;MATH_RESEARCH
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : définition de 'stable_event' (critère ?) | calibration des seuils de maturité
- **source_declaree** : algo protocole ect math formalisation obsidure .txt — lignes 38600-39350
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : NON_FOURNI_PAR_SOURCE
- **implementation_lean** : NON
- **consommateurs_declares** : OBSIDURE;OBSIDURE;MATH_RESEARCH
- **niveau_preuve** : SYMBOLIQUE_SANS_PREUVE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. Métriques opérationnelles de maturité. HOLD_ratio élevé = système qui 'réfléchit avant d'agir'. Complémentaire à IST (structural) vs métriques comportementales.
