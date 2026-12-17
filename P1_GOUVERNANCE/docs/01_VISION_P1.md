# La vision de P1

> Statut : brouillon. Les passages sur la constitution s'appuient sur un projet de texte (V0.3) **non ratifié** ; ils sont paraphrasés, non reproduits.

Cette présentation suit onze étapes. Chacune indique ce qui est **conçu** et, lorsqu'il y a lieu, ce qui est **démontré**.

## 1. Le problème fondamental : intelligence et capacité ne confèrent pas l'autorité
Un agent peut être très intelligent (il raisonne), très capable (il a l'accès technique), et pourtant n'avoir **aucun droit** d'agir : ni sur cet objet, ni pour cette personne, ni à ce moment, ni à cette hauteur. La confusion entre *compétence*, *capacité* et *autorité* est la source la plus banale d'actions illégitimes : on agit parce qu'on le peut.

Le projet de constitution de P1 distingue ainsi des familles d'acteurs aux rôles différents — fondateurs, architectes, administrateurs, vérificateurs, registraires, systèmes, moteurs cognitifs, outils, exécuteurs, particuliers, organisations, institutions — et pose que **tout acteur intégré, humain ou artificiel, relève de la même constitution**. Aucun n'est souverain par nature.

## 2. La causalité : prévenir une action illégitime avant ses conséquences
Les contrôles a posteriori (journaux, alertes, audits) arrivent après l'effet. Pour une action irréversible, c'est trop tard. P1 déplace donc le contrôle **avant** l'effet : une décision (PRE) doit exister, valide et propre à l'opération, pour qu'elle puisse avoir lieu.

Le projet de constitution demande de considérer, pour toute contribution à une action, la causalité, le lieu et le temps, les circonstances, les droits et devoirs, les lois applicables, les autorités concernées et les effets sur les particuliers, les organisations, la société et le vivant. Il précise aussi ce que P1 **ne fait pas** : il ne cherche pas à surveiller systématiquement les comportements privés ni à exercer une fonction générale de police ; sa mission est d'empêcher que **ses propres capacités** soient utilisées pour causer des nuisances illégitimes.

![Cycle PRE / ACT / POST / récupération](../diagrams/03_cycle_pre_act_post_recuperation.svg)

## 3. La constitution comme infrastructure de gouvernance
Dans P1, la constitution n'est pas un texte décoratif : c'est une **infrastructure** qui borne les autorités, répartit les fonctions et sert de référence à des contrôles. Chacune de ses 105 dispositions est suivie dans une matrice de mise en œuvre (statut, test, limite). À ce jour, 105/105 sont **fonctionnellement démontrées** en laboratoire, sous réserve de [réconciliation documentaire](11_RECONCILIATION_DOCUMENTAIRE.md) ; **aucune n'est formellement prouvée** ; le texte **n'est pas ratifié**. Ces trois faits doivent toujours être lus ensemble.

![Évolution des dispositions démontrées](../diagrams/08_evolution_des_dispositions.svg)

## 4. La séparation entre proposition, cognition, décision et exécution
Quatre fonctions que l'on fusionne d'ordinaire sont **séparées** :
- **Proposer** : tout acteur peut proposer ; proposer n'engage personne.
- **Cognition** : analyser, mesurer, éclairer (Sigma, Brody, Obsidure).
- **Décider** : le noyau KX108 décide de l'admissibilité de l'exécution.
- **Exécuter** : les exécuteurs n'agissent qu'après une décision favorable.

Celui qui propose n'est pas celui qui décide ; celui qui décide n'exécute pas ; celui qui exécute ne se vérifie pas lui-même. La restauration d'un effet obéit à la même règle : elle exige une autorité établie, jamais une simple déclaration ([récupération gouvernée](10_RECUPERATION_GOUVERNEE.md)).

![Séparation des pouvoirs](../diagrams/02_separation_des_pouvoirs.svg)

## 5. Le rôle du noyau KX108
KX108 est la **porte de décision**. Sa décision porte une issue explicite — **ALLOW**, **HOLD** ou **BLOCK** — liée à l'action examinée. Par invariant du projet, **l'autorité de décision est KX108 seul** : ni Sigma, ni un agent, ni un exécuteur ne peut la remplacer. L'autorité de KX108 n'est pas modifiée par les campagnes de qualification décrites ici.

## 6. La périphérie Sigma et les agents non souverains
Autour du noyau, une **périphérie consultative** : Sigma mesure, qualifie et donne des avis ; Obsidure propose des constructions ou réparations ; Brody et les moteurs cognitifs analysent. Leurs sorties **éclairent** la décision, elles ne **valent** jamais autorisation. Les agents du client, eux, restent ceux du client : ils sont **gouvernés**, non remplacés.

![Gouvernance multi-agents](../diagrams/05_gouvernance_multi_agents.svg)

## 7. La gouvernance des organisations humaines et artificielles
Une organisation réunit des humains, des agents artificiels, des logiciels et des infrastructures. P1 modélise les rôles et les relations, attribue des **mandats** (fonction, juridiction, opération, périmètre, échéance), permet des **délégations** plus étroites que leur parent et leur **révocation**. Une même identité peut porter plusieurs **casquettes**, mais agit sous une seule à la fois et ne cumule pas préparer et approuver le même dossier.

![Identité, casquettes, mandats et juridictions](../diagrams/04_identite_casquettes_mandats_juridictions.svg)

![Organisation humaine et artificielle](../diagrams/06_organisation_humaine_et_artificielle.svg)

Le projet de constitution prévoit aussi un **droit de contribution externe** : tout acteur externe (particuliers, entreprises clientes, chercheurs, partenaires, institutions) peut signaler une insuffisance ou une erreur. Un signalement n'est **pas une instruction** : il entre en **HOLD passif**, est qualifié en interne, puis peut conduire à une évolution **gouvernée**.

## 8. Le contrôle de l'autonomie progressive
La trajectoire produit comporte trois niveaux : **(1)** gouvernance universelle des infrastructures, logiciels, agents et processus existants ; **(2)** intelligence organisationnelle et optimisation métier ; **(3)** autonomie infrastructurelle progressive (construire, maintenir, réparer certaines capacités). L'autonomie est **graduée et bornée** : chaque pas d'autonomie doit rester soumis aux mêmes mandats, au même PRE et à la même restauration (principe de conception, non démontré au niveau 3). L'autonomie totale n'est pas un préalable de sortie.

## 9. Les preuves obtenues
Validation expérimentale en laboratoire : 472/472 qualifications fonctionnelles, 105/105 dispositions fonctionnellement démontrées, régression native de 856 identités, réconciliation de 69 divergences (68 PASS, 1 bloqué). Voir le [rapport scientifique](04_RAPPORT_SCIENTIFIQUE.md) et le [rapport des qualifications](05_RAPPORT_DES_QUALIFICATIONS.md).

![Résultats des campagnes](../diagrams/09_resultats_des_campagnes.svg)

## 10. Les limites actuelles
Pas de preuve formelle ; équivalence stricte des 124 parcours conditionnels non démontrée ; attestation indépendante opérationnelle non qualifiée ; anti-retour-arrière indépendant non démontré ; aucun parcours client de bout en bout ; ratification, validation juridique et autorisation de production en attente. Voir les [limites](06_LIMITES_SCIENTIFIQUES.md).

## 11. La trajectoire scientifique et industrielle
Voir la [trajectoire](07_TRAJECTOIRE.md) : revue indépendante, preuves externes, qualification physique, puis parcours client authentifié.
