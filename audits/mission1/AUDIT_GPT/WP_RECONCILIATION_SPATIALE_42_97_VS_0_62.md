# World Physique — réconciliation numérique exacte 42,97 vs 0,62 (WP21001-30000)
Source (lecture seule) : `brody-wp8001-8080-isolated-20261213/run_wp21001_30000_transformation_learning.py`, fonction `main()` (l.37–85). Données : `build/wp21001-30000/INDEPENDENT_EXAMS.json` (SHA-256 734f516a…8be67). Recalcul par script Python local (`-I`), non LLM.
- Génération des `spatial_error` : l.70–72 (`est.get("residual")`, valeur `None` si pas d'estimation).
- Expression responsable : l.84, `sum(float(x["spatial_error"] or 99) for x in exams)/len(exams)`. En Python `0.0 or 99 == 99` et `None or 99 == 99`.

| Quantité | Valeur |
|---|---|
| Examens (dénominateur REPORTED) | 1000 |
| résidus None (pas de prédiction) | 200 |
| résidus == 0.0 exact | 229 |
| résidus > 0 | 571 (aucun négatif) |
| Somme des 571 résidus > 0 | 495,9363357424 |
| Résidus non-None (dénominateur RECALC) | 800 |

- **42,96693633574242 (REPORTED)** = (495,93633574 + 99 × (200+229)) / 1000 : égalité exacte avec la valeur stockée (`summary.mean_spatial_error`).
- **0,6199204196780211 (RECALC)** = 495,9363357 / 800 (moyenne sur les 800 non-None, zéros inclus). Moyenne sur les 571 > 0 seulement : 0,86854.
- Décomposition de l'effet de la sentinelle : sans substitution des None seulement → 20,296 ; sans substitution des zéros seulement → 23,167 ; aucune substitution (/1000) → 0,4959. Les 229 zéros (erreur parfaite) pèsent 22,67 points, les 200 None 19,87 points sur 42,97.
- **Conclusion** : 42,97 et 0,62 ne mesurent pas deux phénomènes physiques ; 42,97 est un agrégat à sentinelle 99 (zéro traité comme manquant, bug d'idiome `or`), 0,62 est la moyenne des résidus disponibles. Les deux sont réconciliés exactement. Les données manquantes (200 None) sont à rapporter à part (taux de non-prédiction 20 %) ; elles ne sont pas des erreurs de 99. Valeur historique **non corrigée** ; le rapport garde les deux avec leur définition. Exactitude famille 215/1000 inchangée.
- TRAIN `mean_spatial_error` (~1,6e-5) : autre corpus, autre agrégat (`residual` défaut 99.0 via `.get`), non comparable.
- « 50 000 expériences » : non tranché (10 000 TRAIN confirmés) → registre fondateur.
