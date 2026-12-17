# Récupération gouvernée : ce qui est restauré, ce qui ne l'est pas

> Cette page **remplace** toute formulation générale du type « tout effet sans POST valide est restauré ». La restauration n'est jamais automatique par principe : elle dépend de l'**autorité** et de l'**état transactionnel**. Description conceptuelle d'après les rapports de qualification de laboratoire ; mécanismes internes non divulgués.

![Cycle PRE / ACT / POST / récupération](../diagrams/03_cycle_pre_act_post_recuperation.svg)

## Six cas à distinguer
| # | Cas | Ce qui se passe | Autorité exigée | Niveau de preuve |
|---|---|---|---|---|
| 1 | **Restauration autorisée et authentifiée** | Après un POST HOLD ou BLOCK **authentique**, lié au PRE, au hash d'autorité d'exécution, à la cible et aux scellés, l'état antérieur est restauré après revalidation des liens et de l'identité initiale du fichier | Un POST négatif authentique | Laboratoire (sandbox) |
| 2 | **Récupération après interruption, selon l'état transactionnel** | Un journal d'écriture anticipée authentifié est persisté *avant* l'effet. Après un échec de scellement ou une exception survenus après l'effet, la récupération native restaure l'état antérieur, **sans fabriquer de POST** | PRE authentifié, ticket lié, journal authentifié | Profil de laboratoire détaché; reprise sous PRE authentique **non démontrée** |
| 3 | **Finalité déjà acquise** | Avant l'appel POST, un état de finalisation est publié et synchronisé : à partir de là, **aucune récupération automatique** n'a lieu, car une décision a pu être publiée. Un POST ALLOW authentique et lié permet la finalité locale (jamais un commit Git) | Seul un POST HOLD/BLOCK authentique ouvre un retour arrière | Laboratoire. Restauration après ALLOW sans nouvelle autorité : **non démontrée** |
| 4 | **État physique divergent** | Cible étrangère, modifiée entre-temps, ou écriture de finalité partielle : l'état physique est **conservé** en HOLD ou en quarantaine; rien n'est écrasé | Aucune restauration sans identité initiale vérifiée | Laboratoire |
| 5 | **Absence d'autorité de restauration** | Un code d'échec non authentifié, une déclaration du producteur ou un simple scellement structurel **ne confèrent aucune** autorité : pas de restauration | — | Laboratoire |
| 6 | **Quarantaine** | Incertitude après POST, journal non résolu ou finalisation bloquée : l'état reste en quarantaine. Un journal non résolu bloque la réentrée d'un nouveau PRE. **La quarantaine n'est pas une restauration réussie** | Décision de réconciliation, à construire | Laboratoire; pas de réconciliation autonome après redémarrage |

## Invariants conservés
- Aucun POST n'est **fabriqué**.
- La finalisation n'est jamais effacée ni remplacée par un faux état « validé ».
- La restauration à partir d'un ancien journal **seul** est refusée.
- Un POST négatif n'est pas une preuve de restauration : seule la vérification de l'état physique l'est.

## Ce qui reste à démontrer
Qualification physique sous Windows, concurrence, interruption et reprise sous un PRE authentique ; réconciliation autonome du reçu après redémarrage ; finalité négative unifiée dans le journal ; garantie anti-retour-arrière indépendante.

## Lien avec le simulateur pédagogique
Le scénario S9 du simulateur modélise une politique **volontairement simplifiée** (restauration d'un effet resté sans POST). Il illustre l'idée de journal avant effet, **pas** la sémantique du moteur décrite ici.
