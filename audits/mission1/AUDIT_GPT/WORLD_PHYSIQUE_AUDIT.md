# World Physique + WP21001-30000 — audit lecture seule (16/12/2026)
Invariants: FREEZE=HOLD, RELEASE=HOLD, KX108_AUTHORITY=UNCHANGED, NO_PUSH. Aucune écriture dans World Physique.

## Périmètre
Racine: Desktop\brody-world-physique-obsidien-\brody-wp8001-8080-isolated-20261213 (la plus avancée).
Inventaire AST scripté: `WP_CAPACITES_PAR_FICHIER.csv` (723 .py: 311 brody_world_physique/80 430 l., 322 tests/30 217 l., 88 tools, 2 scripts; 1 591 fonctions test_; tous parsés).
Mentions par fichier (indice lexical, pas preuve): unités/dimensions 381, oracle 238, simulateur 163, invariant 139, état 87, coût 68, transition 50, loi 44, contre-exemple 20.

## Instruments natifs (classes lues en tête de fichier)
- WP021-040: Vector3D, Ray3D, ReceiverPlane, VectorialRaySurfaceSolver, FrameTransform, UnitConverter, NegativeControlDetector -> modèle FORMEL optique/géométrique + contrôle négatif.
- WP061-120: PhysicalUnit/Quantity, solveurs LightShadow, FallKinematics, Collision, Oscillation, Propagation, DeformationTransformation, CrossPhenomenonTransferBridge -> SIMULATEURS/solveurs analytiques (formules codées), pas mesure physique.
- WP121-200: EmpiricalModelDiscoveryEngine (régression symbolique pénalisée), MeasuredDataPoint, ExperientialDiscoveryMemoryBank -> ajustement sur données fournies; statut épistémique à vérifier par relation.
- Plusieurs modules (ex. WP411_420) sont des miroirs de 9 lignes: pas d'instrument propre.
Aucune validation physique empirique (mesure réelle) trouvée: tout est modèle formel / simulation / preuve calculatoire.

## WP21001-30000 (build/wp21001-30000, script run_wp21001_30000_transformation_learning.py, 89 l.)
Existe, contrairement à preuves/11 (HOLD, emails non retrouvés): CHECKPOINT, SCORECARD, 1000 examens, LEARNING_LEDGER 10 000 lignes.
Le build correspond à la variante 10 000 TRAIN (email 16:00), pas aux 50 000 du plan 15:54 -> incohérence documentaire toujours à trancher par AuBin.
Mesuré: train 10 000, transformations estimées/apprises 8 000, réutilisées 1; composition_accuracy 1.0.
Examens indépendants (recalcul script): 215/1000 familles correctes (21,5 %); TRANSLATION 200/200, RIGID 15/200, SIMILARITY/REFLECTION/AFFINE 0/200; 200 sans prédiction; erreur spatiale moyenne 0,62 (max 3,21).
Précision par lot train ≈ 20–23 % (famille). FINAL_REPORT: SPATIAL_TRANSFORMATION_ERROR=42,97 (différent de 0,62 des examens: deux mesures non réconciliées).
Non revendiqué par le rapport lui-même: intention/action, réciprocité, gains génération/reconstruction, interférence mémoire, gain cognitif. Bloqueurs déclarés: pas d'encodeur neuronal (JEPA/INTACT/SADL = adaptations), pas de profondeur (LAMP 2D).
Verdict: WP21001-30000 = HOLD. Généralisation inter-familles NON démontrée (3 familles sur 5 à 0 %). Un fichier présent n'est pas un PASS.

## Restant
Lecture fonction par fonction des solveurs WP061-120 (contrats, entrées/sorties), association tests<->solveur, rejeu sur COPIE TEMP, réconciliation erreur 42,97 vs 0,62, puis X110/X111 (E4 vs C6).
