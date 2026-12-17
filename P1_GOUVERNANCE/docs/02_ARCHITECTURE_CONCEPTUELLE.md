# Architecture conceptuelle

Cette page décrit des **responsabilités et des flux**, jamais des mécanismes internes. Les propriétés réellement démontrées sont indiquées dans la [matrice de maturité](03_MATURITE_DES_CAPACITES.md).

![Architecture constitutionnelle globale](../diagrams/01_architecture_constitutionnelle.svg)

## Les composants et ce qu'ils garantissent
| Composant | Rôle conceptuel | Souverain ? |
|---|---|---|
| **Constitution** | Borne toutes les autorités; répartit les fonctions | Cadre, non ratifié |
| **KX108** | Décide de l'admissibilité de l'exécution (ALLOW, HOLD, BLOCK) | **Seule autorité de décision** |
| **Sigma** (avec Guard, META, routeurs) | Mesure, qualifie, donne des avis | Non |
| **Obsidure** | Propose des constructions ou réparations | Non |
| **Brody et moteurs cognitifs, mémoire fractale** | Analysent, proposent (par exemple revue sémantique de neutralité) | Non |
| **OS0 à OS4** | Couches par lesquelles cheminent les demandes; chacune conserve le contexte d'autorité ou s'arrête en HOLD | Non |
| **Binder, Writer, exécuteurs, agents** | Exécutent, après un ALLOW propre à l'opération | Non |
| **Registraire, vérificateurs** | Enregistrent les autorités; vérifient preuves et conformité | Fonctions distinctes |
| **Preuve, audit, replay** | Reçus, journaux, anti-rejeu, restitution | Non |

## Le parcours de référence d'une demande
Demande structurée du client → canonicalisation prudente → résolution des contrats et du domaine applicables → avis Sigma lorsqu'il existe → préparation Obsidure si demandée → **PRE / KX108** → exécuteur autorisé → **POST**, reçu, audit et replay.

Les étapes non disponibles ou non qualifiées s'arrêtent en **HOLD** : elles ne sont jamais contournées. Dans l'état actuel, ce parcours est démontré par morceaux en laboratoire ; **aucun parcours client complet** n'est encore qualifié.

## Séparation des pouvoirs
![Séparation des pouvoirs](../diagrams/02_separation_des_pouvoirs.svg)

## PRE, ACT, POST et récupération
![Cycle PRE / ACT / POST](../diagrams/03_cycle_pre_act_post_recuperation.svg)

- **PRE** : décision avant tout effet. Un HOLD n'autorise rien ; il reste **local** au dossier concerné.
- **ACT** : exécution bornée à ce que PRE a autorisé, avec un journal écrit avant l'effet.
- **POST** : contrôle de l'effet. Un POST négatif **authentifié** peut ouvrir une restauration autorisée. Un code d'échec non authentifié n'a aucune autorité de restauration.
- **Récupération** : après interruption, la suite dépend de l'état transactionnel : restauration seulement si elle est autorisée et authentifiée ; finalité déjà acquise, état physique divergent ou autorité absente conduisent à la **quarantaine**, jamais à une restauration implicite. Voir [Récupération gouvernée](10_RECUPERATION_GOUVERNEE.md).

## Identités, casquettes, mandats, juridictions
![Identité, casquettes, mandats et juridictions](../diagrams/04_identite_casquettes_mandats_juridictions.svg)

## Gouvernance multi-agents
![Gouvernance multi-agents](../diagrams/05_gouvernance_multi_agents.svg)

Un agent compétent **propose**. Il ne s'attribue pas d'autorité et n'approuve pas sa propre proposition. Retirer un mandat retire l'autorité sans toucher à la compétence. Un HOLD sur un dossier ne contamine pas les autres.

## Organisations humaines et artificielles
![Organisation humaine et artificielle](../diagrams/06_organisation_humaine_et_artificielle.svg)

## Ce que cette page ne dit pas
Algorithmes, formats, protocoles, signatures, clés, registres et code sont propriétaires ou ne sont jamais divulgués. Voir [Protection et diffusion](08_PROTECTION_ET_DIFFUSION.md).
