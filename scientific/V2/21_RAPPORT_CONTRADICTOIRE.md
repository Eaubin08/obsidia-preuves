# 21 — Rapport contradictoire (revue adverse de ce rapport)

| Risque | Test appliqué | Résultat |
|---|---|---|
| L'index cite des fichiers qui ont changé | SHA-256 recalculé de 12 560 sources | 0 divergence |
| Chronologie déduite des dates | comparaison mtime | mtime = copie ; non utilisée |
| Un instrument « ancien » n'est qu'une copie X138 | recherche de toutes les copies + SHA | cross_oracle X32→X36 ; FORMULAS_CONTRACTS X138 seul |
| Métrique 1.0 sur une cellule HOLD | lecture cross_dependency_metrics + code x20 | diagnostique ; verdict de cellule = HOLD |
| 126 cellules = « couverture complète » | décomposition 21×2×3 | cardinal observé seulement |
| Comptage par noms de fichiers | revue du script | non probant ; signalé dans 01/15 |
| Oracle indépendant | lecture cross_oracle.py | dépend des features du générateur |
| Possibles erreurs du présent audit | non relu : x21_evaluate_v3 en entier, generate_x29_suite, X82/X106 arêtes | limite déclarée |


## Addendum V2 (clôture checkpoint 6)
Voir 43_RAPPORT_CONTRADICTOIRE_V2.md et 42_ANOMALIES_RUNTIME_QUALIFIEES.md. Deux anomalies runtime confirmées par exécution sur copie TEMP (Shazam `_PATTERN_MAP` décalé ; Memory World Mapper casse minuscule/MAJUSCULE), non corrigées. Concordance : 45_CONCORDANCE_V2.csv.
