# Limites scientifiques

Ces limites font partie des résultats. Aucune ne doit être omise lors d'une citation.

## Limites de preuve
1. **Aucune preuve formelle.** 0/105 dispositions formellement prouvées. Les dispositions sont fonctionnellement démontrées sur données synthétiques.
2. **Équivalence stricte intégrale non démontrée.** 124 parcours conditionnels : 113 correspondances nominales et 11 complémentaires examinées. Pour ces 11, certaines assertions historiques sont conservées textuellement, certaines reprises par exécution des corps historiques, certaines adaptées ; l'équivalence sémantique n'est pas démontrée. Une correspondance nominale n'est pas une équivalence.
3. **Les 124 SKIP natifs sont conservés** et ne sont ni convertis en PASS ni comptés comme preuve d'exécution native.
4. **Attestation indépendante opérationnelle (C132) non qualifiée.** Le PRE authentique canonique est en HOLD; aucun ALLOW n'a été fabriqué.
5. **BLOCK authentique non établi.** Seul le refus d'un enregistrement dont la porte a été falsifiée en BLOCK est démontré en sandbox.
6. **Anti-retour-arrière indépendant non démontré.**

## Limites de méthode
7. **Un test sur les 69 reste bloqué** : il vérifie l'authenticité d'une décision persistée par un HMAC qui exige la clé noyau opérationnelle. Cette clé n'a pas été utilisée; le test n'a pas été exécuté. Ce n'est ni une défaillance démontrée, ni un succès.
8. **Résultat composite.** 731/732 PASS natifs additionne un rejeu incomplet (663) et un rejeu isolé reconstitué (68).
9. **Attribution des causes.** Pour 62 des 69 tests, la cause est nommée par l'erreur d'origine; pour 7, c'est une conséquence aval non isolée par ablation. Aucun code moteur n'a été modifié.
10. **Empreintes de dépendances = état constaté,** non confrontées à un manifeste signé d'origine.
11. **Isolation logicielle,** pas un pare-feu du système. Aucune tentative réseau ni exécutable refusé journalisé.
12. **Fraîcheur des chiffres.** Les 472 qualifications sont recomptées depuis des JUnit existants, non ré-exécutées. Les 105 dispositions et les 146 sous-tests viennent de rapports historiques identifiés et **ne sont pas présentés comme fraîchement rejoués**.
13. **521 tests supplémentaires.** Rejeu en environnement incomplet; seuls 37 échecs « produit et administration » rejoués (37/37 PASS, diagnostic). Les 10 autres échecs ne sont pas traités.
14. **Périmètre d'exécution.** Windows pour les campagnes; Python 3.13.3 et pytest 9.0.3. Le simulateur public a été rejoué indépendamment sous Python 3.13.5 Linux.
15. **Démonstrateur public.** Pédagogique et synthétique : pas KX108, sans autorité cryptographique, sans preuve native.

## Limites de produit et de gouvernance
16. **Aucun parcours client de bout en bout** : accès client effectif 1/15 fonctionnalités (état du 14/12/2026).
17. **Offres B2B, B2C, B2G non établies** dans les documents de consolidation examinés. Le traitement constitutionnel des remontées externes B2B et B2C est une disposition, non une offre.
18. **Ratification, validation juridique, autorisation de production** : en attente.
19. **Rôles décrits au niveau conceptuel** : KX108, Sigma, Brody, Obsidure et OS0–OS4 sont décrits d'après les documents de consolidation, sans divulgation de mécanismes.

## Limites ajoutées en V3.1
20. **Réconciliation documentaire.** 105/105 est une vue unique par identifiant ; la table initiale R08 conserve un statut ancien (article 53) ; le texte d'introduction de la section S29 n'est pas aligné avec son tableau ; 104 dispositions n'ont pas été recalculées à S31. Voir [le document 11](11_RECONCILIATION_DOCUMENTAIRE.md).
21. **Récupération gouvernée.** La restauration n'est ni générale ni automatique : elle dépend de l'autorité et de l'état transactionnel. Restauration après ALLOW sans nouvelle autorité, reprise sous PRE authentique, réconciliation après redémarrage et finalité négative unifiée ne sont pas démontrées. Voir [le document 10](10_RECUPERATION_GOUVERNEE.md).
22. **Périmètre des statuts de capacité.** La matrice décrit exclusivement P1. « Envisagée » ou « non établie » ne signifie pas inexistante ailleurs dans Obsidia (par exemple pour la mémoire fractale, dont le composant est décrit comme un chantier distinct, non évalué ici).
23. **Simulateur.** Le scénario S9 modélise une récupération simplifiée ; il n'illustre pas la sémantique du moteur.
24. **Recouvrement des campagnes.** Les campagnes sont distinctes administrativement, mais leurs assertions et propriétés peuvent se recouvrir ; aucune addition n'est valide.
