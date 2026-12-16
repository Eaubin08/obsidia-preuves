# 00 — État de l'art scientifique Obsidia PRÉ-X138 (audit privé, 15/12/2026)

Invariants : FREEZE=HOLD · RELEASE=HOLD · KX108_AUTHORITY=UNCHANGED · aucun push/remote/publication/envoi. Sources en lecture seule ; extractions dans des copies temporaires.

## 1. Frontière X138 (preuve)
- L'index `OBSIDIA_F10_X1_TO_LATEST_FULL_HISTORY.csv` couvre 12 560 fichiers, jalons X21→X144 ; **12 560/12 560 SHA-256 recalculés conformes**.
- X137 = `x137-ucr24-activation-transversale`, **X138 = `x138-ucr25-integration-canonique`** (2 123 fichiers, `canonical_shadow`/`exact_canonical_copy`), X139 = `x139-ucr26-revue-certification-transversale`. La série X118+ est la série UCR (intégration).
- Classification : PRE_X138_ORIGINAL = 10268 fichiers ; FRONTIERE_X138 = 2123 ; POST_X138_HISTORICAL_REFERENCE = 144 ; à classer = 25.
- Les dates de fichiers sont des dates de copie (non probantes). Aucune succession linéaire supposée.
- Piège : plusieurs instruments cités (`cross_oracle.py`, `cross_roles_v2.py`, `scientific_cross_bridge.py`, `FORMULAS_CONTRACTS.jsonl`) n'apparaissent dans les copies X138 qu'avec un SHA différent des versions antérieures. `cross_oracle.py` : première apparition **X32** (variantes X33, X33-R1, X34, X35, X36) ; `cross_roles_v2.py` : **X36**. `FORMULAS_CONTRACTS.jsonl` (formule Lyapunov de gouvernance) : retrouvé **uniquement dans la copie X138** → classé FRONTIERE_X138, jamais attribué au pré-X138.

## 2. Instruments scientifiques réellement lus (code)
- `evals/x19_evaluate.py` : 18 familles (vocabulary, morphology, conjugation, agreement, noun_groups, subject_predicate, objects_recipients, prepositions_complements, coordination_subordination, active_passive, negation_interrogation, grammatical_ambiguity, pronouns_coreference, tense_aspect, grammar_correction, idioms, discourse_context, native_generation). Contrat X19 : **1 SCORABLE (subject_predicate), 8 DIAGNOSTIC, 9 HOLD**.
- `evals/x20/metrics.py` : formules réelles — précision tp/(tp+fp), rappel tp/(tp+fn), F0 = précision, Fβ=(1+β²)tp/((1+β²)tp+β²fn+fp), Jaccard tp/(tp+fp+fn), taux de faux rattachements fp/(tp+fp), relations manquantes fn/(tp+fn). **Dénominateur nul ⇒ None (vide ≠ 0)**. Macro = moyenne sur cellules notées seulement. Aucune métrique relationnelle ne promeut un HOLD en PASS (note de certification du code).
- `evals/x21_metrics.py` : ajoute les groupes de profondeur 2/3/4 (`cross_depth_N`) ; profondeurs >6 clauses non couvertes (texte du code).
- `evals/x21_evaluate_v3.py` : contrats de cellule croisée dépendant des mécanismes actifs (subject_span, predicate_head_span, composition ; + complement_kind/span, agreement, voice/passive spans, negation, lemmes/tense_aspect ; + source_preservation et governance_boundary).
- `cross_oracle.py` (X32→X36) : gold dérivé de `row['oracle']['features']` et `tree.connectors` fournis par le **générateur** (bornes de clauses, liens COORDINATION/SUBORDINATION, polarité locale, candidats passifs, fenêtre d'hôte préposée FR) ⇒ indépendance vis-à-vis du moteur, **pas vis-à-vis du générateur** (risque de circularité à qualifier).

## 3. Matrices de cellules (vérifié sur CSV)
- `paired_126_cells` : 21 familles (18 + cross_depth_2/3/4) × 2 langues × 3 séries = **126** ; 108 = 18×6 ; 18 croisées = 3×6. C'est un cardinal de cellules observées, pas l'ensemble des produits possibles.
- `hold_10_families_60_cells` : 10 familles HOLD × 6 = 60 ; sous-contrat PASS 100 alors que famille complète HOLD 100 ⇒ sous-contrat ≠ certification.
- `cross_dependency_metrics` (18 cellules) : PASS=0, HOLD=100 avec précision/rappel sujet 1.0 et `complete_graph_accuracy` **vide** (non mesuré).
- « AB/ABC » (profondeur de chaînes de clauses) ≠ modes d'ablation A/B/C de X93/X94.
- La formule algébrique d'un produit cartésien A×B entre familles n'est **pas** présente dans les CSV inspectés (Suite 04) : NOT_FOUND.

## 4. Graphes
X82 : 397 signatures de graphe de dépendances (langue, multiensemble de relations) ; X106 : 29 vagues de topologies cumulées. Ce sont des **signatures, pas des graphes** : arêtes par instance non retrouvées (PARTIAL). Une signature n'est pas une classe d'isomorphie.

## 5. Mathématiques
`MATH_MEMORY_INDEX.json` (copie périphérique en lecture seule, PRÉ-X138) : 134 objets (law 24, model 18, protocol 17, algorithm 17, structure 16, concept 11, formula 8, theorem 5, open_problem 5, …) ; statuts PROVISIONAL 114, CANONICAL_CANDIDATE 17, MISSING_CONTEXT 3. Niveau de qualification : **DOCUMENTED** uniquement (aucune exécution/preuve formelle établie ici). Équations P107/P161/F20B : non retrouvées (MISSING_SOURCE) ; aucune reconstruction inventée.

## 6. Ce qui a été réellement rejoué (mission 1, pertinent ici)
HARD : 3/3 rejeux identiques (SHA CSV) ; 1 239 échecs reconstruits ; X88 million : P 0.967615, R 1.0, F1 0.983541 recalculés. Verdicts par cas des moteurs (X110/X111) : non rejoués. Validation externe indépendante (G) : aucune.

## 7. Limites majeures
Voir `22_LIMITES_ET_AFFIRMATIONS_AUTORISEES.md` et `17`/`18` (CSV).

## 8. Registres produits (lignes)
| fichier | lignes |
|---|---|
| 01_REGISTRE_92_CATEGORIES.csv | 92 |
| 02_DICTIONNAIRE_EXHAUSTIF_METRIQUES.csv | 698 |
| 03_REGISTRE_FORMULES_MATHEMATIQUES.csv | 137 |
| 04_ALGORITHMES_ET_METHODES.csv | 12400 |
| 05_FAMILLES_ET_SOUS_FAMILLES.csv | 18 |
| 06_PRODUITS_CROISES_AB_ABC.csv | 144 |
| 07_MATRICES_ET_CELLULES.csv | 312 |
| 08_GRAPHES_AST_TOPOLOGIES.csv | 426 |
| 09_ORACLES_ET_CONTRATS.csv | 853 |
| 10_PRODUCTEURS_CONSOMMATEURS_IO.csv | 102 |
| 11_METRIQUES_DIFFERENTIELLES.csv | 2595 |
| 12_APPRENTISSAGE_ET_TRANSFERT.csv | 911 |
| 13_CAMPAGNES_EXPERIMENTALES.csv | 120 |
| 14_CHRONOLOGIE_SCIENTIFIQUE.csv | 120 |
| 15_MATRICE_GENERATIONS_CATEGORIES.csv | 224 |
| 16_PREUVES_ET_REPRODUCTIBILITE.csv | 8 |
| 17_INCOHERENCES_ET_RESOLUTIONS.csv | 10 |
| 18_PATRIMOINE_NON_RETROUVE.csv | 10 |
| 19_PROVENANCE_ET_EMPREINTES.csv | 12560 |


## Addendum V2 (clôture checkpoint 6)
Mission 2 V2 ajoute : mémoire mathématique native (134 fiches, 40 + fiches_math/), 34 arbres (24, 38, 41), relations et graphe (27, 28), compositions (29, 37), déduplication (31), sources manquantes (35), frontière (32), atlas enrichi (34), concordance (45). Delta : 33_DELTA_MISSION2_V1_V2.md.
