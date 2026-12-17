# Rapport scientifique public

> Statut : brouillon pour revue. Tous les chiffres proviennent de la version V2 auditée extérieurement (16/16 empreintes publiques et 13/13 privées conformes ; simulateur rejoué sous Python 3.13.5 Linux : 9 scénarios, 29/29 étapes conformes).

## Nature de la preuve : trois choses à ne pas confondre
1. **Preuve formelle** : démonstration mathématique d'une propriété pour tous les cas. **Aucune** des 105 dispositions n'est formellement prouvée (0/105).
2. **Validation expérimentale** : comportement **observé** sur des cas de test de laboratoire. C'est ce que démontrent les campagnes ci-dessous. Un test qui passe montre l'absence d'échec sur les cas testés, pas une propriété universelle.
3. **Autorisation opérationnelle** : décision humaine et institutionnelle de mettre en service. **Non accordée** (HOLD).

![Niveaux de preuve](../diagrams/07_niveaux_de_preuve.svg)

## Règles de lecture
- Les **124 SKIP natifs** ne sont jamais comptés comme PASS.
- Les campagnes qui **se recouvrent** ne sont pas additionnées (les 223 qualifications S35-A servent de sandbox aux 124 parcours natifs conditionnels).
- Les chiffres sont marqués **rejoués** ou **repris de rapports historiques**.
- Les campagnes sont **distinctes administrativement**, mais leurs assertions et propriétés peuvent **se recouvrir** : aucune addition entre campagnes n'est valide sans analyse de recouvrement.
- Les étiquettes de campagne **B1 à B2H** désignent des lots de qualification, **pas** des segments de marché B2B, B2C ou B2G.

## Les sept familles de qualification
Pour chacune : question, hypothèse, propriété, méthode, résultat, limite de validité, modalité de revue indépendante.


### F1 — Régression native historique (856 identités)

| Attribut | Contenu |
|---|---|
| **Question scientifique** | Le runtime consolidé préserve-t-il le comportement de chaque test natif historique ? |
| **Hypothèse testée** | Chaque identité de test conserve son statut historique (PASS ou SKIP) dans un environnement équivalent. |
| **Propriété recherchée** | Continuité de comportement : aucun test historiquement réussi ne devient défaillant. |
| **Méthode de qualification** | Comparaison identité par identité entre le rejeu natif historique et un rejeu courant, puis réconciliation en environnement isolé complet des divergences. |
| **Résultat observé** | 732 PASS + 124 SKIP historiques (146 sous-tests PASS). Rejeu en environnement incomplet : 663 PASS et 124 SKIP identiques, 69 PASS devenus FAIL. Réconciliation isolée : **68 PASS, 1 bloqué, 0 défaillance logique**. Les 68 échecs résolus étaient dus à des dépendances absentes de l'environnement de rejeu, non à la logique; le 69e exige un secret. |
| **Limite de validité** | Résultat **composite** de deux environnements (663 + 68 = 731/732 PASS), pas un rejeu unique. 1 test exige un secret opérationnel : non exécuté. 7 causes « aval » non isolées par ablation. Les 732, 124 et 146 sont repris de rapports historiques. |
| **Modalité de revue indépendante** | Rejeu supervisé des 69 tests dans l'environnement fourni; examen des 7 causes aval; proposition d'ablations. |

### F2 — 124 parcours conditionnels (SKIP natifs) et leur sandbox

| Attribut | Contenu |
|---|---|
| **Question scientifique** | Le comportement gouverné attendu est-il vérifié en laboratoire lorsque la condition native (un PRE ALLOW avec attestation indépendante) est absente ? |
| **Hypothèse testée** | Les assertions historiques peuvent être exercées avec un PRE de laboratoire détaché, sans fabriquer d'ALLOW ni accorder d'autorité de production. |
| **Propriété recherchée** | Refus avant le noyau d'un enregistrement falsifié ; HOLD d'un PRE authentique ; restauration sous POST négatif authentifié ; garde réservé au laboratoire. |
| **Méthode de qualification** | 223 tests de laboratoire isolés (S35-A), fixtures détachées, aucune écriture hors racines de fixture; mise en correspondance avec les 124 parcours natifs. |
| **Résultat observé** | 223/223 PASS. 124 parcours : **113 correspondances nominales** et **11 correspondances complémentaires** examinées dans les sources. Sur ces 11 : 3 reprennent les assertions par exécution du corps historique, 6 conservent du texte d'assertion et l'adaptent, 2 sont adaptées. |
| **Limite de validité** | **Équivalence stricte non démontrée** ; une correspondance nominale n'est pas une équivalence. Les 124 restent SKIP natifs. Un BLOCK authentique n'est pas établi. Mesure de reprise textuelle : heuristique pouvant sous-estimer. La restauration sous POST négatif authentifié est un cas parmi six (voir [récupération gouvernée](10_RECUPERATION_GOUVERNEE.md)). |
| **Modalité de revue indépendante** | Revue humaine indépendante des 11 correspondances, test par test, et d'un échantillon des 113 nominales. |

### F3 — Campagnes de réunification B1 à B2G

| Attribut | Contenu |
|---|---|
| **Question scientifique** | Les constructions locales historiques, intégrées au runtime canonique, conservent-elles leurs assertions ? |
| **Hypothèse testée** | Intégrer des constructions locales ne dégrade pas leurs garanties historiques. |
| **Propriété recherchée** | Conservation des assertions historiques après intégration. |
| **Méthode de qualification** | Lots de qualification successifs (B1, B2A à B2G) rejoués en laboratoire et comparés aux reçus historiques; déduplication exacte des corps de test (53 corps uniques pour 270 références). |
| **Résultat observé** | 187/187 PASS : B1 10, B2A 36, B2B 8, B2C 15, B2D 17, B2E 21, B2F 63, B2G 17. Aucun échec, erreur ni SKIP. |
| **Limite de validité** | Laboratoire seulement. Les lots se recouvrent partiellement avec d'autres campagnes : ne pas les ajouter aux 856 identités natives. |
| **Modalité de revue indépendante** | Rejeu supervisé de lots choisis par le relecteur; contrôle de la déduplication. |

### F4 — Qualification des composants et du store (B2H)

| Attribut | Contenu |
|---|---|
| **Question scientifique** | Les composants et le store introduits par le lot B2H se comportent-ils comme spécifié ? |
| **Hypothèse testée** | Les composants B2H1-Q et B2H2A respectent leurs contrats en laboratoire. |
| **Propriété recherchée** | Conformité aux contrats de composants et d'un store de laboratoire. |
| **Méthode de qualification** | Deux lots de qualification (B2H1-Q et B2H2A) rejoués en laboratoire. |
| **Résultat observé** | 62/62 PASS (22 + 40). Aucun échec, erreur ni SKIP. |
| **Limite de validité** | Laboratoire seulement; aucun registre actif n'a été modifié. |
| **Modalité de revue indépendante** | Rejeu supervisé; examen des contrats de composants sous charte. |

### F5 — 105 dispositions constitutionnelles

| Attribut | Contenu |
|---|---|
| **Question scientifique** | Chaque disposition du projet de constitution possède-t-elle un parcours fonctionnel démontré ? |
| **Hypothèse testée** | Une disposition est opérationnalisable en un comportement testable sur données synthétiques. |
| **Propriété recherchée** | Existence d'une démonstration fonctionnelle par disposition, tracée dans une matrice de mise en œuvre. |
| **Méthode de qualification** | Clôtures successives (S22 à S31) : implémentation d'un parcours, test ciblé, régression globale, mise à jour de la matrice; neutralité sémantique de l'article 11 sur corpus synthétique borné. |
| **Résultat observé** | 105/105 fonctionnellement démontrées (progression 25, 45, 71, 74, 79, 95, 100, 104, 105). Sous réserve de [réconciliation documentaire](11_RECONCILIATION_DOCUMENTAIRE.md). |
| **Limite de validité** | **Démonstration fonctionnelle, non preuve formelle** (0/105). Texte non ratifié; ratification, validation juridique et activation en attente. Rapport historique, non rejoué ici. L'article 53 n'est démontré que pour la classification des familles; 104 dispositions n'ont pas été recalculées à S31. |
| **Modalité de revue indépendante** | Contre-expertise d'un échantillon de dispositions par un relecteur indépendant; formalisation progressive des plus critiques. |

### F6 — Tests supplémentaires hors périmètre historique (521)

| Attribut | Contenu |
|---|---|
| **Question scientifique** | Les composants développés après le périmètre historique passent-ils leurs tests ? |
| **Hypothèse testée** | Les composants produit et administration se comportent comme prévu. |
| **Propriété recherchée** | Comportement de composants produit, administration et traducteur. |
| **Méthode de qualification** | Rejeu en environnement incomplet; seuls 37 échecs « produit et administration » rejoués en isolation, à titre de diagnostic. |
| **Résultat observé** | 463 PASS, 47 FAIL, 11 SKIP en environnement incomplet. Les 37 échecs « produit et administration » passent 37/37 (réconciliations « P1 Produit et administration ») en environnement isolé complet. |
| **Limite de validité** | Campagne distincte, non additionnée. Les 10 autres échecs (traducteur, autres composants) ne sont pas traités. Classement en groupes par nom de suite. |
| **Modalité de revue indépendante** | Hors périmètre de la revue scientifique initiale; peut être ajouté sur demande. |

### F7 — Démonstrateur pédagogique (examples/)

| Attribut | Contenu |
|---|---|
| **Question scientifique** | Un lecteur extérieur peut-il voir fonctionner les principes de gouvernance sans accès au projet ? |
| **Hypothèse testée** | Des scénarios synthétiques rendent les principes observables. |
| **Propriété recherchée** | Illustration : autorisation contextuelle, refus hors mandat, séparation des fonctions, délégation et révocation, refus d'auto-autorisation, HOLD local, anti-rejeu, PRE/POST, récupération. |
| **Méthode de qualification** | Simulateur autonome, déterministe, rejoué indépendamment sous Python 3.13.5 Linux. |
| **Résultat observé** | 9 scénarios, 29 étapes, 29/29 conformes; transcription JSON et sortie texte conformes. |
| **Limite de validité** | **Aucune valeur de preuve sur le moteur** : pas KX108, aucune autorité cryptographique, journal en mémoire, scénarios prédéfinis. |
| **Modalité de revue indépendante** | Rejeu libre par tout lecteur. |

## Synthèse
Les résultats sont cohérents et reproductibles **dans leur périmètre de laboratoire**. Ils ne constituent ni une preuve formelle, ni une attestation indépendante, ni une autorisation de production. La suite scientifique naturelle est la revue indépendante sous charte et la production des preuves externes (voir [trajectoire](07_TRAJECTOIRE.md)).

## Provenance
Chaque chiffre est relié à sa source, sa fraîcheur et son éventuel recouvrement dans [`data/CAMPAIGN_RESULTS.csv`](../data/CAMPAIGN_RESULTS.csv). Les empreintes figurent dans `MANIFEST_SHA256.csv`.
