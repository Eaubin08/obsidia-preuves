# ACP — ACP — Boucle Action → Calibration → Progression

- **type** : protocol
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- ACP : Boucle d'activation
-- A = Action(micro_acte) : déclenchement minimal
-- C = Calibration(feedback) : ajustement basé sur retour immédiat
-- P = Progression(calibration) : incrément d'apprentissage / réduction de chemin
-- ACP(état_t) → état_{t+1} = ACP(état_t, Action, Calibration, Progression)
-- Convergence : espace de recherche se réduit à chaque itération
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : ACP = Action → Calibration → Progression. Boucle d'activation fondamentale d'Obsidia. Principe : démarrer par une action minimale (micro-acte), recevoir un feedback immédiat de calibration, progresser de manière incrémentale. Inspiré de la neuro-logique (action → dopamine → réduction friction). S'intègre dans le cycle global : Étincelle → ACP → AVDR → Feedback IA-Humain. ACP est le premier bloc de la boucle : il initialise l'élan sans attendre la motivation. Métriques : seuil de déclenchement, taux de réponse action→feedback, temps de convergence, coût initial par déclenchement.
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : AVDR;Bio_Frugalite_Obsidienne;Balance_Exponentielle
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : OBSIDURE;MATH_RESEARCH
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : définition formelle du seuil de déclenchement | formule du taux de réponse action→feedback | critère de terminaison (quand arrêter l'itération ?)
- **source_declaree** : algo protocole ect math formalisation obsidure .txt (2026-06-25) — lignes 9594, 9618, 9631, 9650, 10061, 10121-10132
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : NON_FOURNI_PAR_SOURCE
- **implementation_lean** : NON
- **consommateurs_declares** : OBSIDURE;OBSIDURE;MATH_RESEARCH
- **niveau_preuve** : SYMBOLIQUE_SANS_PREUVE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. ACP est le moteur d'amorçage d'Obsidia. Différent d'AVDR : ACP initialise, AVDR valide et réintègre. Lien avec la neuro-logique : l'action remplace la motivation (action → dopamine → élan). Bloc 1 du cycle global Étincelle → ACP → AVDR → Feedback.
