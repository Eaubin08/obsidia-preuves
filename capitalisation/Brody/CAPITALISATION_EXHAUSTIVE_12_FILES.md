# CAPITALISATION EXHAUSTIVE — 12 FILES TYPÉES BRODY (`0 LLM`)

> **Gouvernance** : `BRODY_MUTATION=FALSE`, `KX108_MUTATION=FALSE`, `AUTO_REPAIR_ALLOWED=FALSE`, `OTHER_RUNS_INTERRUPTED=FALSE`, `FREEZE=HOLD`.

## 1. Dénominateur réel & Complétude
- **Fichiers de tests** : `1 395` (`tests/`), décomposés en **`15 551` scénarios collectables** (AST `def test_*`).
- **12 files typées par nature d'objet** (`200` items structurés) :
  1. `01_Patrimoine_historique` (`19`)
  2. `02_Concordance_reunification` (`1`)
  3. `03_Capacites_natives` (`103` : 78 familles + 25 organes)
  4. `04_Relations_producteurs_consommateurs` (`2` : `MERGE01` 25 578 paires, `MERGE02` 12 544 lignes)
  5. `05_Contrats_formules_math` (`12`)
  6. `06_Oracles_independants` (`14`, incluant `verify_all.py` isolé via `isolated_mirror_subdirs=["proofs/verifiers"]`)
  7. `07_Metriques_scientifiques` (`37`)
  8. `08_Experiences_historiques` (`4`)
  9. `09_Ablations_cognitives` (`1`)
  10. `10_Memoire_continuite` (`3`)
  11. `11_Regressions_historiques` (`3`)
  12. `12_Maturite_multidimensionnelle` (`1`)
- **`denominator_complete = false`** : le dénominateur patrimonial reste explicitement incomplet tant que les sources manquantes (`RF_*.jsonl`, `LEARNING_LEDGER.jsonl`, `OBSIDIA_ALL_FAMILIES_METRICS.csv`, `OBSIDIA_F10_X1_TO_LATEST_FULL_HISTORY.csv`, `INDEPENDENT_EXAMS.json`, `TRANSFORMATION_SCORECARD.json`, `MASSIVE_NATIVE_BUILD_ACTUAL_REPORT.json`, `FINAL_REPORT.md`, `relations_matrix`) n'ont pas été récupérées depuis le portable ou GitHub.
