# Rapport des qualifications

> **Les campagnes sont distinctes administrativement, mais leurs assertions et propriétés peuvent se recouvrir : aucune addition entre campagnes n'est valide.** Tous les chiffres de la V2 sont conservés. Colonne **Fraîcheur** : *rejoué* = exécuté dans la campagne; *recompté* = résultats existants recomptés; *historique* = repris d'un rapport, non rejoué.

![Résultats des campagnes](../diagrams/09_resultats_des_campagnes.svg)

## A. Qualifications fonctionnelles en laboratoire

| Lot | Résultat | Fraîcheur |
|---|---:|---|
| S35-A | 223/223 PASS | recompté |
| B1 | 10/10 | recompté |
| B2A | 36/36 | recompté |
| B2B | 8/8 | recompté |
| B2C | 15/15 | recompté |
| B2D | 17/17 | recompté |
| B2E | 21/21 | recompté |
| B2F | 63/63 | recompté |
| B2G | 17/17 | recompté |
| B2H (22 + 40) | 62/62 | recompté |
| **Total** | **472/472 PASS, 0 FAIL/ERROR/SKIP** | recompté |

Trois ensembles disjoints : 223 + 187 + 62.

## B. Régression native historique

| Mesure | Valeur | Fraîcheur |
|---|---:|---|
| Identités natives | 856 (732 PASS + 124 SKIP) | historique |
| Sous-tests PASS | 146 | historique (journal natif final) |
| Rejeu en environnement incomplet | 663 PASS + 124 SKIP identiques, 69 PASS→FAIL | rejoué (incomplet) |
| Réconciliation isolée des 69 | **68 PASS, 1 BLOCKED, 0 FAIL_LOGIC_CONFIRMED** | rejoué, deux fois |
| PASS natifs après réconciliation | 731/732 (composite) | composite de deux environnements |

### Causes des 69 échecs du rejeu incomplet

| Cause | Tests |
|---|---:|
| Bundles historiques absents de l'environnement | 41 |
| Fichiers du dépôt non suivis absents | 11 |
| Moteur de revue sémantique (article 11) absent | 5 |
| Contexte Git absent | 3 |
| Baseline historique absente | 1 |
| Conséquence aval d'un environnement incomplet | 7 |
| État opérationnel persisté (secret requis) | 1 |

Aucun code moteur n'a été modifié. Le test bloqué exige la clé noyau opérationnelle : **non exécuté, statut BLOCKED maintenu**.

## C. Constitution et parcours conditionnels

| Mesure | Valeur | Fraîcheur |
|---|---|---|
| Dispositions | 105 inventoriées; 105/105 fonctionnellement démontrées (S31, 12/12/2026) **sous réserve de [réconciliation documentaire](11_RECONCILIATION_DOCUMENTAIRE.md)**; 0 preuve formelle | historique |
| Parcours conditionnels | 124 SKIP natifs : 113 nominaux + 11 complémentaires; équivalence stricte non démontrée | documents existants |
| Les 11 | 3 par exécution du corps historique, 6 conservés textuellement et adaptés, 2 adaptés | analyse documentaire |

## D. Tests supplémentaires (521) — campagne distincte

| Résultat | Valeur |
|---|---|
| En environnement incomplet | 463 PASS, 47 FAIL, 11 SKIP |
| Dont « produit et administration » en FAIL, rejoués en isolation (réconciliations P1 Produit) | **37/37 PASS** (diagnostic) |
| Autres échecs (traducteur, autres composants) | non traités |

## E. Simulateur pédagogique — hors preuve

9 scénarios, 29 étapes, 29/29 conformes (rejoué indépendamment sous Python 3.13.5 Linux). Aucune valeur de preuve sur le moteur.

## Ce qu'il ne faut pas faire

- Additionner A et B : les 223 S35-A servent de sandbox aux 124 parcours natifs.
- Compter les 124 SKIP comme PASS.
- Présenter les 105 dispositions ou les 146 sous-tests comme rejoués.
- Lire B2B ou B2G comme des segments de marché.

Provenance détaillée : [`data/CAMPAIGN_RESULTS.csv`](../data/CAMPAIGN_RESULTS.csv) et [`data/PUBLIC_TEST_METRICS.csv`](../data/PUBLIC_TEST_METRICS.csv).
