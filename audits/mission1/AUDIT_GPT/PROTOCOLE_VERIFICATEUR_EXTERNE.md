# Protocole vérificateur externe
FREEZE=HOLD · RELEASE=HOLD · KX108_AUTHORITY=UNCHANGED · CANONICAL_PROMOTION=FALSE · GITHUB_PUSH=FALSE · REAL_EXTERNAL_PUBLICATION=FALSE
1. Vérifier le manifeste SHA-256 du ZIP (MANIFEST_SHA256.txt).
2. Recalcul WP (aucun moteur): charger INDEPENDENT_EXAMS.json (SHA 734f516a…8be67) avec `python -I`; compter None=200, 0.0=229, >0=571; vérifier 42.96693633574242 et 0.6199204196780211.
3. Replay non fait à effectuer sur COPIE TEMP: x110_runner (C0–C6), x111_runner; comparer 600/600, C6 450/450, delayed 150/150, X111 225/250.
4. Replay E4: exécuter p1_p2_p3_p4_native_chain_and_e4.py; confirmer E4 5/6 et E0–E3 identiques codés.
5. Replay à faire avec scorer indépendant (réécrit hors isolat) pour tester la circularité.
6. Lire les sources manquantes listées dans DEPENDANCES_MANQUANTES.md.
Interdit: modifier les sources, pousser, publier.
