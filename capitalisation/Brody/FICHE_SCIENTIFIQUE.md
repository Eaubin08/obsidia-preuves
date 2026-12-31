# FICHE SCIENTIFIQUE — CHANTIER BRODY (`BRODY_X138`)

> **Statut du document** : Rectification approfondie (sans exécution de nouvelle campagne ni interruption du run actif).  
> **Périmètre patrimonial** : `17 742` fichiers (`15 634` SHA-256 uniques, `2 108` doublons, `1 565,13 Mo`), `4 876` fichiers code, `1 645` fichiers de tests, `18 184` scénarios recensés.

---

## 1. Objectif initial du chantier
Construire un système cognitif, mémoriel et physique complet (`BRODY_X138`) capable d'analyser des états du monde (finance, terrain, GPS, blockchain, langage), de raisonner via des moteurs combinatoires et des graphes mémoriels, tout en soumettant toute action sensible à l'autorité constitutionnelle `KX108_ONLY`.

---

## 2. Historique de sa construction et évolution architecturale
1. **Noyau `brody/` & `sigma/`** : séparation entre calcul cognitif (`brody`), garde consultatif (`sigma`) et frontière décisionnelle (`x108` / `formal` Lean).
2. **Couche d'API et Workbench (`apps/obsidia_api`, `apps/obsidia-workbench`)** : exposition de routes REST multi-domaines (`status`, `brody`, `translation`, `context`, `memory`, `gencoin`, `graphiti`, `x108`, `os3`, `worldcalls`, `blockchain`, `audit`) et d'une interface `WORKBENCH_V2`.
3. **Extensions mémorielles et terrain** : indexation `_graphiti_readonly_indexes`, mémoire native `_obsidia_native_memory`, ponts terrain (`runtime_terrain_bank_trading_gps`, `domain_packets`, `periphery`), couche combinatoire (`combinatorial_coverage_layer`).

---

## 3. Organes, moteurs, capacités et maturité multidimensionnelle

| Organe / Couche | Rôle & Mécanismes | Maturité historique démontrée | Maturité runtime canonique actuel | Coopération réelle |
| :--- | :--- | :--- | :--- | :--- |
| **API `obsidia_api` (`21` routes auditées)** | Routes `brody`, `x108`, `memory`, `context`, `translation`, `blockchain`, `graphiti`, `os3`, `worldcalls`, `audit` | `QUALIFIE` (`audit_regression_report.json`: `21/21 PASS`, `0` échec, `readonly=true`) | `REUNI` *(run actif non interrompu)* | Coopère via import transitif (`status`: `313` transitifs, `brody`: `32`, `x108`: `32`, `blockchain`: `73`) |
| **Couche combinatoire (`combinatorial_coverage_layer`)** | `boundary_case_generator.py`, `test_vector_generator.py` | `EXECUTE_NATIVEMENT` | `REUNI` | Alimente les cas limites et vecteurs de test hors production |
| **Mémoire & Indexation (`graphiti` / `_obsidia_native_memory`)** | Indexation en lecture seule, épisodes `.graph-memory/graphiti-preview` | `EXECUTE_NATIVEMENT` | `REUNI` | Connecté à `apps.obsidia_api.routes.graphiti` et `memory` |
| **Ponts domaine & Périphérie (`domain_packets`, `periphery`)** | Ponts `bank`, `trading`, `gps` (`CONTRACT: DOMAIN_BRIDGE_ONLY`) | `EXECUTE_NATIVEMENT` *(voir fiche GPS)* | `REUNI` | Transmet des observations qualifiées vers `P3-05` / `X-108` sans décider |
| **Noyau formel (`formal/` Lean)** | Contrats formels et frontières `X-108` | `PARTIEL` (`BLOCKED_PROTECTED` pour clôture finale) | `CONSERVE` | Référencé par la gouvernance, non clos formellement sur périphéries physiques |

---

## 4. Architecture : Endpoints exposés vs Mécanismes internes
- **Exposés (API / UI)** : `21` modules de routes vérifiés dans `audit_regression_report.json` + `obsidia-workbench` V2 (`WORKBENCH_V2_UI_REPORT.md`, `OS_TRAD_REVERSE_IR_UI_REPORT.md`).
- **Internes natifs** : génération combinatoire (`boundary_case_generator.py`), ponts `domain_packets` (`DOMAIN_BRIDGE_ONLY`), garde consultatif `sigma`, index Graphiti lecture seule.
- **Invariant d'autorité** : `decision_authority = KX108_ONLY` vérifié sur les routes auditées ; `BRODY_SOVEREIGNTY = NONE`.

---

## 5. Statut probatoire : historique vs runtime actuel
- **Preuves historiques toujours applicables** :
  - `audit/legacy_root/audit_regression_report.json` : **21/21 routes PASS** (`0` échec, mode `readonly=true`, `decision_authority=KX108_ONLY`).
  - Fermetures réelles de la périphérie GPS hébergée dans `BRODY_X138` (`PASS_FGI_HOSTILE_RF_NAV_PVT_PARTIAL_TEMPORAL_CHAIN`).
- **Preuves non corroborées dans le Harness actuel** : les `18 184` scénarios recensés dans l'arbre `BRODY_X138` n'ont pas été rejoués depuis le Harness car le chantier Brody reste un run actif protégé (`BRODY_MUTATION=FALSE`, `OTHER_RUNS_INTERRUPTED=FALSE`).
- **Acquis vs séparés vs coopérants** : l'API, le routage `brody ↔ x108` et les ponts terrain coopèrent en lecture/bridge ; les preuves Lean protégées et la certification multi-capteurs restent distinctes.

---

## 6. Limites et obligations restantes
1. Ne pas interrompre les travaux actifs `F10_RF` (`F10_RF_ISOLATED_ENGINES_QUEUE`, `F10_RF_NATIVE_FORGE_750_QUEUE`, `F10_RF_OP28_114_QUEUE`, `F10_RF_OP29_96_QUEUE`, `F10_RF_RESIDUAL_STRUCTURAL_QUEUE`) ni `OP32-B` (`F10_RF_OP32_QUEUE`).
2. Réutiliser en priorité les preuves historiques vérifiées de `BRODY_X138_R50_PORTABLE` (`X138–X144` `396/400`, `MILLION` `1M/1M PASS`, `HARD` `20k/20k PASS`, `W14–W20` `12/12`, `X101/G6–G8` `4/4`, `ir+translator` `47/48`, `21/21` routes API, `18/18` benchmark W11, ablations `12/14`, `2 437` oracles scientifiques `x53..x111`).
3. Rejouer de façon isolée et sans plafond patrimonial les `1 441` fichiers de tests recensés sur `BRODY_X138_R50_PORTABLE` en bloquant les tests à risque d'écriture sur worktree actif (`UNSAFE_WRITE_BLOCKED_ON_ACTIVE_WORKTREE`) et en résolvant `PIL`/`cv2`/`numpy`/`torch` uniquement dans un environnement isolé dédié.
4. Maintenir la séparation stricte entre `Brody` (`BRODY_SOVEREIGNTY=NONE`), `Obsidure` (`OBSIDURE_SOVEREIGNTY=NONE`) et `KX108_ONLY` (`RELEASE=HOLD`).
