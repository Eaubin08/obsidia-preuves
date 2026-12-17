# Protection et niveaux de diffusion

Quatre niveaux, strictement séparés.

| Niveau | Contenu | Exemples | Accès |
|---|---|---|---|
| **PUBLIC** | Vision, architecture conceptuelle, propriétés, métriques, limites, illustrations | Ce dossier : documents, diagrammes, simulateur pédagogique | Libre, selon la licence validée |
| **PRIVATE REVIEW** | Matrices, assertions, provenance, dépendances, procédures contrôlées | Matrice des 124 parcours, revue sémantique, résultats des 69 tests, empreintes de dépendances, procédure de rejeu | Relecteur indépendant, **charte signée**, rejeu supervisé, sans redistribution du moteur |
| **STRICTLY PROPRIETARY** | Moteur et mécanismes internes sensibles | Code du moteur de décision, de Sigma, d'exécution et de restauration; formats et protocoles internes; suites de tests complètes | Non diffusé; usage dans l'environnement du titulaire uniquement |
| **NEVER DISCLOSED** | Secrets | Clés privées, clé noyau, secrets opérationnels, registres actifs, magasins de décisions opérationnels | Jamais, **y compris en revue** |

## Principes
- Une revue **vérifie** ; elle ne donne pas accès au moteur en redistribution.
- Rien n'est publié automatiquement ; toute publication exige une validation humaine.
- Le dossier public ne contient ni chemin local, ni identité, ni trace interne brute, ni extrait de code propriétaire.

## Documents juridiques
Le [projet de licence](../legal/LICENSE_DRAFT.md) et le projet de charte de revue sont des **brouillons à soumettre à validation juridique**. Ils ne constituent pas des contrats.
