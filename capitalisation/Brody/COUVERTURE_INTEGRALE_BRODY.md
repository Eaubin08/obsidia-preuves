# COUVERTURE INTÉGRALE DU CORPUS BRODY — OPERATIONAL-08 BIS (`0 LLM`)

> **Gouvernance** : `BRODY_MUTATION=FALSE`, `KX108_MUTATION=FALSE`, `OTHER_RUNS_INTERRUPTED=FALSE`, `AUTO_REPAIR_METIER=FALSE`, `RELEASE=HOLD`.

## 1. Clarification des 442 qualifications réactivées OP08
- Aucune qualification n'a été perdue :
  - `Brody` (`178` réactivées) : `10` passées, `1` échouée, `167` en attente d'exécution (`TEST_DISPONIBLE_NON_EXECUTE`).
  - `Education` (`104` réactivées) : `68` passées, `8` échouées, `28` en attente.
  - `World_Physique` (`160` réactivées) : `160` en attente.
- `run_op08_resolution.py --mode requalify` distingue désormais explicitement `reactivated_now`, `pending_execution`, `executed_passed`, `executed_failed` et `still_blocked`.

## 2. Dénominateur exhaustif 10 états (`denominator_complete = false`)
- **Sources PC_FIXE découvertes** : `186` (`184` restantes à couvrir hors `BRODY_X138_R50_PORTABLE` et `brody-wp8001-8080-isolated-20261213`).
- **Fichiers de tests** : `1 774` décomposés en **`16 627` scénarios collectables** (`queues/PC_FIXE/brody_integral/brody_scenarios_collectable_queue.json`).
- **Lignes MERGE01/MERGE02** : `25 088` (`12 544` + `12 544`) structurées en `6` unités de concordance (`queues/PC_FIXE/brody_integral/brody_merge_concordance_queue.json`).
- **Items raccordés** : `18 537` (`14 185` exécutables en attente, `1 297` exécutés, `821` preuves valides, `2 811` bloqués/dépendances/autorité, `59` indisponibles).
