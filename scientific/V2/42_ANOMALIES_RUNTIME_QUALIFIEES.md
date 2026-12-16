# 42 — Anomalies runtime : qualification par exécution (copie TEMP, modules historiques inchangés)
Script : 42_test_diagnostic_runtime.py (importe une copie TEMP des 6 modules ; python -I).
## A — Shazam cognitif : CONFIRMED_BY_EXECUTION
- Activer les arbres d'un motif par id canonique (dim=id-1) → AUCUN motif détecté (6/6 motifs).
- Activer dim=clé du motif (donc arbre id+1) → les 6 motifs sont détectés.
- Conclusion : _PATTERN_MAP est comparé à dominant_ids (0-based) ; les clés sont donc des dimensions, pas des ids canoniques. Si les clés étaient pensées en ids 1-based, les motifs déclenchent sur les arbres id+1 (décalage d'un cran). Intention d'origine non prouvée.
- Bornes : arbre 1 → dim 0, id 1 ; arbre 34 → dim 33, id 34 ; un 35e élément est tronqué. Motif {26,27,33} : atteignable uniquement avec dims 26,27,33 (arbres 27,28,34).
## B — Memory World Mapper : CONFIRMED_BY_EXECUTION
- Domaines registre (MAJUSCULES) : COGNITION, EPISTEMICS, GOVERNANCE, INFRASTRUCTURE, I_FONDAMENTAUX, META, PLANNING, SOCIAL, TEMPORAL.
- _MEMORY_DOMAINS={memory,context,epistemics} ; _WORLD_DOMAINS={governance,ethics,planning,social} (minuscules). Aucune normalisation.
- Résultat : memory_relevance=0.0 et world_relevance=0.0 pour chacun des 9 domaines, et pour un mélange EPISTEMICS+SOCIAL+PLANNING+GOVERNANCE.
- Diagnostic isolé (lower() dans le test, pas dans le module) : mémoire 0.25, monde 0.75 sur ce mélange.
- Aucun module corrigé. Le runtime n'est pas modifié.
