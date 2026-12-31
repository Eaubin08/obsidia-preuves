# FICHE SCIENTIFIQUE — UNIVERSAL WORLD GRAPH (`UWG`)

> **Statut du document** : Rectification approfondie (intégration des rapports `V0.11`, `V0.13`, `V0.15` et `V0.96`).  
> **Périmètre patrimonial** : `3 099` fichiers (`2 900` SHA-256 uniques, `199` doublons, `6 632,75 Mo`), `753` fichiers code, `148` fichiers de tests, `673` scénarios recensés.

---

## 1. Objectif initial du chantier
Construire un graphe de connaissances universel, adressé par sources et traçable (`worldgraph`, `api_server.py`, `runtime_cli.py`), capable d'acquérir, d'indexer, de synthétiser et de vérifier la répétition sémantique (`anti_ouroboros`) sans halluciner de preuves empiriques absentes.

---

## 2. Évolution architecturale et résultats mesurés (`V0.11` → `V0.96`)
1. **Scénarios de connaissances réelles (`REAL_KNOWLEDGE_SCENARIOS_REPORT_V0.11.md`)** :
   - Exécution locale en mémoire sur le catalogue doctrinal `V0.9` (sans accès réseau) :
     - *Physique (Newton / gravité)* : `0` enregistrement → **`BLOCKED`** (aucune source physique locale).
     - *Histoire (origine / méthode de réciprocité)* : `12` enregistrements de méthode, `3` références sources (candidats documentaires uniquement).
     - *Mathématiques (équilibre exponentiel)* : `6` enregistrements de méthode, `3` références sources (description historique, pas une preuve mathématique).
     - *Biologie (stigmergie fourmis/abeilles)* : `3` enregistrements de méthode, `3` références sources (doctrine bio-inspirée, pas d'observation biologique).
2. **Détection sémantique Anti-Ouroboros (`ANTI_OUROBOROS_SEMANTIC_REPORT_V0.13.md`)** :
   - `anti_ouroboros.semantic_repetition` détecte les répétitions exactes normalisées `(sujet, prédicat, objet, unité)` avec `similarity_used=false` et `truth_effect=false`.
   - Statut explicite **`PARTIAL`** : paraphrase, traduction, équivalence relationnelle complexe et inférence sémantique générale non établies.
3. **Convergence fonctionnelle (`FUNCTIONAL_CONVERGENCE_REPORT_V0.15.md`)** :
   - Chaîne complète observée : `world.query -> content.comprehend -> semantics.compose -> language.analyze -> summary.compose`.
   - **`98` capacités enregistrées** et partagées.
   - Événements émis observés : `native_memory.recorded=72`, `exploration.path_recorded=6`, `content.comprehended=2`, `semantic.content_composed=2`, `source.acquired=2`, `synthesis.created=2`.
4. **Passage à l'échelle (`V0.96`)** :
   - `208 290` nœuds, `207 712` relations, `3 074` contrats, `480` tests historiques recensés.

---

## 3. Organes, capacités et maturité multidimensionnelle

| Organe / Mécanisme | Capacités & Mesures | Maturité historique démontrée | Maturité runtime canonique actuel | Coopération réelle |
| :--- | :--- | :--- | :--- | :--- |
| **Pipeline `world.query → summary.compose` (`V0.15`)** | `98` capacités enregistrées, chaîne en 5 étapes | `QUALIFIE_FONCTIONNEL` *(événements `V0.15` attestés)* | `REUNI` | Les 5 étapes coopèrent et alimentent `native_memory` (`72` événements) |
| **Anti-Ouroboros (`V0.13`)** | Détection de répétition exacte normalisée (`truth_effect=false`) | `PARTIEL` | `REUNI` | Protège le graphe sans requalifier ni supprimer les assertions |
| **Catalogue doctrinal & Mémoire (`V0.9` / `V0.11`)** | Activation cross-mémorielle sur sources locales hashées | `EXECUTE_NATIVEMENT` *(hors validation empirique)* | `REUNI` | Coopère localement mais reste `BLOCKED` pour les faits empiriques absents |
| **Graphe `V0.96` & CLI (`runtime_cli.py`, `api_server.py`)** | `208 290` nœuds, `207 712` relations, `3 074` contrats, `480` tests | `QUALIFIE_HISTORIQUE` | `REUNI` *(en attente de rejeu `673` scénarios)* | API et CLI unifiés dans `universal-world-graph` |

---

## 4. Statut probatoire : historique vs runtime actuel
- **Preuves historiques toujours applicables** : `FUNCTIONAL_CONVERGENCE_REPORT_V0.15.md` (`98` capacités, pipeline 5 étapes), `REAL_KNOWLEDGE_SCENARIOS_REPORT_V0.11.md` (comportement honnête `BLOCKED` sans source physique), `ANTI_OUROBOROS_SEMANTIC_REPORT_V0.13.md` (`PARTIAL`).
- **Preuves à corroborer / rejouer** : les `480` tests historiques `V0.96` et les `673` scénarios recensés dans l'inventaire exhaustif restent à rejouer dans la file autonome du Harness.

---

## 5. Limites et obligations restantes
1. Rejouer les `673` scénarios et les `480` tests `V0.96` dans la file autonome.
2. Étendre `anti_ouroboros` au-delà de la répétition exacte normalisée (actuellement `PARTIAL`).
3. Ne pas confondre activation de doctrine locale (`V0.11`) et acquisition de sources scientifiques empiriques externes.
