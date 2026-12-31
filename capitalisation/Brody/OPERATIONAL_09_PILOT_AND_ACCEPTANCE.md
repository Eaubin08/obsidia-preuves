# OPERATIONAL-09 — PREUVES D'ACCEPTATION OPÉRATIONNELLE (8 CRITÈRES)

> **Gouvernance** : `BRODY_MUTATION=FALSE`, `KX108_MUTATION=FALSE`, `OTHER_RUNS_INTERRUPTED=FALSE`, `GLOBAL_CONFIG_MUTATION=FALSE`, `AUTO_REPAIR_METIER=FALSE`, `FORCE_PUSH=FALSE`, `DEPLOYMENT=NONE`, `RELEASE=HOLD`.

## Vérification des 8 critères sur pilote réel (`0 LLM`)
1. **Source parmi les restantes alimentant les files** : `7` sources analysées sur `321` candidates (`sources_exploitation_ledger.json`), `1 574` tests (`1 019` + `555`) injectés dans `queues/PC_FIXE/op09/op09_discovered_sources_queue.json`.
2. **Traitement individuel MERGE01/MERGE02** : `75` lignes individuelles traitées (`merge01_offset=75`), verdicts persistés (`MATCHED_EXACT_PATH_IN_RUNTIME: 59`, `MATCHED_VARIANT_BY_FILENAME: 16`) dans `merge_individual_ledger.jsonl`. Dénominateur expliqué : `25 578` paires = `13 034` exactes (`3 710` + `9 324`) + `12 544` lignes `QUEUE.jsonl` (`8 990` `NO_PATH_MATCH` + `3 554` `PATH_VARIANT`).
3. **Collecte native produisant des unités exécutables** : `2` fichiers collectés via `pytest --collect-only -q` en dossier temporaire isolé -> `16` nodeids (`collection_errors: 0`).
4. **Qualification réactivée consommée par l'exécuteur** : `Brody_queue.json` (`executed: 2`, `reused: 834`) + `op09_discovered_sources_queue.json` (`executed: 16`).
5. **Persistance et reprise** : passe 2 reprise sans réexécution de `5 -> 7` sources et de `50 -> 75` lignes MERGE.
6. **Conservation des preuves existantes** : `834` preuves réutilisées intactes.
7. **Protection des sources actives** : `isolated_copy=True` + `active_worktree_guard=True`, aucune mutation de worktree actif.
8. **Capitalisation du résultat nouvellement produit** : checkpoints enregistrés dans `113_REGISTRE_CAPITALISATION_CHANTIERS.json` et `vendor/obsidia-preuves-integration/capitalisation/Brody/`.
