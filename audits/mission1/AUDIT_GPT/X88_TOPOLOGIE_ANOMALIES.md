# X88 — anomalies cum_dep_graphs (B1→B2, B50→B51)
Date 16/12/2026 · lecture seule · aucune CSV modifiée.

## Code producteur (trouvé)
`obsidia-brody/_local_audits/F10_G14_R8_NATIVE_METHOD_EXECUTION_20261127/replay_root/x89-isolated/million_runner_x88.py` (l.57-60, 100, 114) et `million_runner_x86.py` (l.169-214).
- signature = `(language, tuple(sorted(relations)))` ; `cum_graphs` = ensemble Python en mémoire, reconstruit au démarrage depuis `result_*.json["graphs"]`, puis `cum_graphs |= b_graphs` ; `cum_dep_graphs = len(cum_graphs)`.
- Conséquence : la valeur cumulée dépend du processus/reprise ; un résultat relu sans `graphs` n'alimente pas l'ensemble.

## B1→B2 (1663→1627) — DÉMONTRÉ (rejeu sur result_001..006 de x29/x86 `million_batches`)
Les ensembles `graphs` de B1–B6 sont persistés. Recalcul :
| B | batch | cum enregistré | union vraie B1..Bn | union B2..Bn |
|1|1663|1663|1663|–|
|2|1627|1627|2449|1627|
|3|1671|2465|3082|2465|
|4|1629|3046|3563|3046|
|5|1661|3569|4023|3569|
|6|1627|3979|4386|3979|
Le cumul enregistré = union B2..Bn à l'identique (6/6) : **B1 est absent de l'ensemble cumulé**. Le « 1627 » n'est donc pas une baisse réelle mais un cumul qui exclut B1 (artefact de reprise/cache). Le cumul vrai à B2 est 2449.
Limite : cause exacte de l'exclusion de B1 (processus séparé/cache sans graphs) = hypothèse compatible avec le code, non observée.

## B50→B51 (12471→5643) — NON RÉSOLU
Seuls les `result_001..006` avec `graphs` sont disponibles ; B50/B51 non rejouables (lots bruts absents). Même mécanisme plausible (ensemble repris partiellement à la bascule DISCOVERY→CERT / reprise), non démontré.

## Conséquence sur le chiffre 17 101
Le cumul final (17 101 signatures) vient d'un ensemble potentiellement incomplet : **borne inférieure, pas cardinal exact** des signatures distinctes. Unions/intersections par famille, profondeur, profil : impossibles (graphs non persistés hors B1–6). Le recalcul indépendant de 17 101 depuis le corpus régénéré (déjà fait : 17 101 signatures) reste valable comme comptage de régénération, distinct du cumul runner.

---
# ADDENDUM 16/12/2026 — CORRECTION ET COMPLÉMENT (source : x88-isolated/million_batches, 300 fichiers)
**Correction** : la section « B50→B51 NON RÉSOLU / graphs persistés seulement B1–6 » est erronée : j'avais lu le dossier `x86-isolated` (6 lots). Le dossier `x88-isolated/million_batches` contient **300 fichiers = 100 `batch_NNN.jsonl.gz` (entrées, 10 000 cas) + 100 `batch_NNN.seal.json` (manifeste : rows, unique_ast, corpus_sha256) + 100 `result_NNN.json` (agrégats métriques + liste `graphs` = signatures `(langue, relations triées)` du lot + cum_dep_graphs)**. Aucune trace par cas, aucun checkpoint (ceux-ci sont dans X88_MILLION_CHECKPOINTS.csv). Les ensembles de signatures des 100 lots sont donc **persistés** ; unions/intersections sont reconstructibles.

## Vérifications directes (ensembles originaux, `python -I`)
B1=1663, B2=1627, union=2449, intersection=841, exclusifs 822/786, Jaccard=0,34340547 → **identique à GPT**.
Matrice B1–B6 (intersections, Jaccard 0,332–0,353, nouveautés vs précédents 1663/786/633/481/460/363, redondance 0/841/1038/1148/1201/1264, unions cumulées 1663/2449/3082/3563/4023/4386) : calculée, à exporter en CSV (`X88_MATRICE_B1_B6.csv`).

## Cardinalités des 17 101 signatures
- Union des 100 ensembles persistés = **17 101 exactement** (historique reconstruit, depuis les sets d'origine).
- cum enregistré B100 = 17 101 (historique observé) ; corpus régénéré = 17 101 (déjà vérifié).
- La qualification « borne inférieure » est **retirée** : l'union exacte des ensembles persistés est connue. Réserve : égalité de cardinal ≠ preuve d'identité des ensembles, mais ici l'union est calculée sur les sets historiques eux-mêmes. Identité avec l'ensemble du corpus régénéré : non testée ensemble par ensemble (à faire si utile).

## cum_dep_graphs enregistré vs union vraie (100 lots)
- B1 et B52–B100 (50 lots) : enregistré == union vraie (51 au total, B1 inclus).
- B2–B10 : enregistré < union (B2 = union B2..B2 ; B3–B10 = union B2..Bn pour B2–B10 ; B1 absent).
- **B11–B50 (40 lots) : enregistré > union vraie des lots persistés** (ex. B11 6193 vs 5925 ; B50 12471 vs 12351). Un cumul ne peut excéder l'union de ses propres lots : l'ensemble cumulé enregistré **n'est pas composé des seuls graphes persistés** dans ces `result_*.json`. B2–B51 ne correspondent à aucune union contiguë de lots persistés (recherche exhaustive des fenêtres [s..e]).
- B50 enregistré (12471) == union vraie B1..B51 (12471) ; B51 enregistré 5643 (−6828 vs union) : sans correspondance.
- Qualification : **erreur de cumul/persistance avérée sur B2–B51 (écart enregistré/recomputé), cause non démontrée** (reprises multi-processus, régénération ultérieure des result_*.json, ou cache : hypothèses non testées). Hors scope : moteur (les graphs par lot et métriques PASS/TP/FP/FN ne sont pas touchés), protocole (non établi). B52–B100 cohérents. Le total final 17 101 n'est pas affecté (union exacte).
- Conséquence : les colonnes `cum_dep_graphs` de B2–B51 dans X88_MILLION_METRICS.csv ne doivent pas être citées comme cardinal cumulé ; utiliser l'union recalculée.
