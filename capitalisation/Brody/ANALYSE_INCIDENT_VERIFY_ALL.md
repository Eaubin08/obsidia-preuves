# ANALYSE INCIDENT — `active_worktree_mutation_detected:BRODY-NATIVE-verify_all`

- **Cause** : `proofs/verifiers/verify_all.py` utilise `os.path.dirname(os.path.abspath(__file__))` pour écrire `PROOFKIT_REPORT.json`, contournant la redirection `cwd`/`TEMP`.
- **Preuve** : `git status --porcelain proofs/verifiers/` -> `?? proofs/verifiers/PROOFKIT_REPORT.json` (mutation produite par le script lancé, non concurrente).
- **Action** : aucune suppression/restauration automatique (`BRODY_MUTATION=FALSE`). Renforcement via `isolated_mirror_subdirs` (copie du sous-répertoire minimal dans `iso_dir` pour isoler `__file__`) et application de `assess_test_write_safety` aux `native_verifiers`.
