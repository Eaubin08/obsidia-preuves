# Exemples — simulateur pédagogique

> **Ce simulateur n'est pas KX108 et n'est pas une reproduction du moteur propriétaire de P1.**

## Ce que ce simulateur est
Un programme **jouet**, en bibliothèque standard Python, qui rend visibles des principes de gouvernance sur des **scénarios prédéfinis** et des **données entièrement synthétiques**.

## Ce qu'il n'est pas
- Il **ne possède aucune autorité cryptographique** : aucune signature, aucune clé, aucune authentification.
- Il **n'est pas KX108** et n'en est ni une réduction ni une approximation.
- Il **ne fournit aucune preuve native** : un scénario réussi ici ne dit rien de la qualification du moteur.
- Il utilise un **journal en mémoire**, perdu à la fin du programme.
- Il **illustre des scénarios prédéfinis** : il ne gouverne aucun système réel.

## Lancer
Python 3.9 ou plus, sans dépendance ni réseau :

```
python p1_public_demo.py            # tous les scénarios
python p1_public_demo.py --scenario S4
python p1_public_demo.py --json     # transcription JSON
python p1_public_demo.py --check    # code retour 0 si toutes les décisions attendues sont observées
```
Sous Windows, `run_demo.cmd` ; sous Linux ou macOS, `sh run_demo.sh`.

`expected_output.txt` et `expected_transcript.json` donnent la sortie attendue : **9 scénarios, 29 étapes**. Le simulateur est déterministe. Il a été rejoué indépendamment sous Python 3.13.5 Linux : 29/29 conformes, transcription JSON exacte, sortie texte conforme.

## Scénarios
| Id | Principe illustré |
|---|---|
| S1 | Autorisation contextuelle : même identité et fonction, montant différent → ALLOW ou HOLD |
| S2 | Refus hors mandat (fonction ou juridiction non détenue) |
| S3 | Séparation des fonctions d'une même identité sur un même dossier |
| S4 | Délégation bornée et révocation en cascade |
| S5 | Refus d'auto-autorisation d'un agent |
| S6 | HOLD local non contagieux |
| S7 | Prévention du rejeu |
| S8 | Exécution conditionnelle : aucun effet sans ALLOW, POST de confirmation |
| S9 | POST négatif et interruption : récupération gouvernée |

## Attention : le scénario S9 est une politique simplifiée
S9 montre l'idée d'un **journal écrit avant l'effet** et d'une restauration d'un effet resté sans POST. C'est une **politique de démonstration volontairement simplifiée**. Dans le moteur, la restauration dépend de l'autorité et de l'état transactionnel (finalité acquise, état physique divergent, autorité absente, quarantaine). Voir [Récupération gouvernée](../docs/10_RECUPERATION_GOUVERNEE.md). Le simulateur n'a pas été modifié : il reste identique à la version auditée.

## Lecture
Les exemples utilisent volontairement des dossiers simples (montants, approbations) pour la lisibilité. Cela **ne réduit pas P1 à une approbation de factures** : les mêmes principes s'appliquent à toute action, à tout acteur et à toute infrastructure dans le périmètre décrit par la [vision](../docs/01_VISION_P1.md).
