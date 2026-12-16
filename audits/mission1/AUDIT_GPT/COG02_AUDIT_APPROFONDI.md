# COG02 — audit approfondi (lecture seule, 16/12/2026)
Racine : x138-ucr25-integration-canonique/exact_canonical_copy. Aucun build actif touché (pytest PID 3364 et WP30000 non à moi).

## Constats prouvés
- Outillage (tools/cog02_*.py, 4 fichiers + sources.json) : **indexeur lexical** stdlib. Sa doc et summary.json déclarent `runtime_execution=NOT_PERFORMED`, `semantic_equivalence=NOT_ASSERTED`. Il ne prouve donc ni exécution ni équivalence.
- Index de validation : 19 721 fichiers, 38 419 symboles (33 324 dédupliqués), 512 groupes byte-identiques, 334 038 lignes producteur/consommateur, toutes `same_textual_symbol` (relation textuelle, pas un appel).
- Contrat `runtime_wiring/cog02_user_turn_contract.py` : observateur passif de TurnRecord ; exige 6 appels producteurs (os_trad_ir, shazam, active_cognitive_reduction, pre_reasoning_calibrator, final_sense_halo, action_meaning_validator) et la frontière KX108_ONLY. Absence d'appel = HOLD. Seul consommateur : `apps/obsidia_api/routes/brody.py`.
- 39 fichiers .py mentionnent « cog02 » (34 impl, 4 outils, 1 câblage), tous parsables AST (COG02_CAPACITES_PAR_FICHIER.csv).
- **Aucun test du dossier tests/ ne nomme cog02** (0 fichier) ; les tests cognition/integration_cognition existent mais sans référence explicite : le lien test↔COG02 n'est pas établi par nom.
- COG02_PATCH_BACKUPS : dossier vide/inexistant au listing (0 entrée comptée) — à revérifier, non conclu.

## Qualification (preuve du dépôt 06-cog02)
688/690 source candidate (99,71 %) ; 615 identiques/déclarées ; 478 exécutions producteur observées (dont 423 cas PASS+FAIL) ; 212 sans exécution ; clôture historique 325/690 (47,10 %). Campagne 18 229 résultats : PASS 14 762, FAIL 985, BLOCKED 2 211. Comparaison conceptuelle OPEN_SEPARATE_DEFECT ; régression canonique NOT_RUN ; REPAIR05 = PASS mais lots non tous rejoués.
Niveaux par référence : inventoriée 690 > source 688 > exécutée 478 > clôturée 325. Les 365 restantes ne sont PAS validées.

## Reste ouvert
Séparation historique / post-X138 par référence (nécessite dates des 39 fichiers vs frontière X138) ; appels réels prouvés par exécution sur copie TEMP ; corrélation tests↔références. Verdict COG02 : **HOLD (47,10 % clôturé)**, jamais PASS.

## Controles restant ouverts (consignes 16/12)
1. Separation historique/post-X138 par reference. 2. Association reelle tests<->objets COG02 (independante du nom; l'absence de test nomme COG02 ne prouve pas l'absence de couverture). 3. Qualification des 6 producteurs contractuels. 4. Verification arguments/retours/contrats/effets/resultats de ces producteurs. 5. Verification COG02_PATCH_BACKUPS. 6. Rejeu sur copie temporaire sans interferer avec les builds actifs. 7. Qualification semantique des relations producteur/consommateur (relations textuelles != fonctionnelles).
