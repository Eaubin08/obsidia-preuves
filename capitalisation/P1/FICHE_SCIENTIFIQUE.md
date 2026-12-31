# FICHE SCIENTIFIQUE — CHANTIER P1 (GOUVERNANCE CONSTITUTIONNELLE & PRODUIT)

> **Statut du document** : Rectification approfondie (sans exécution de nouvelle campagne ni interruption du run actif).  
> **Périmètre patrimonial** : `6 507` fichiers (`5 004` SHA-256 uniques, `1 503` doublons, `2 087,57 Mo`), `3 000` fichiers code, `935` fichiers de tests, `10 810` scénarios recensés.

---

## 1. Objectif initial du chantier
Construire le cœur de gouvernance souveraine d'Obsidia (`KX108_ONLY`) : une console et un moteur constitutionnel capables de décider (`ALLOW` / `HOLD` / `DENY`), de tracer chaque mandat, délégation, responsabilité et preuve (`C675` Merkle, `C875` juridictions), sans jamais déléguer l'autorité décisionnelle à l'interface ni à un composant consultatif (`Sigma`).

---

## 2. Historique de sa construction et évolution architecturale
1. **Socle CLI & Contrats d'administration (`BUILD01–BUILD06`)** : mise en place de `obsidia_product_admin_cli_v1.py`, des contrats `P1_PRODUCT_ADMIN_DATA_V1` / `P1_PRODUCT_ADMIN_REQUEST_V1` et du refus natif `EXPLICIT_PARENT_MANDATE_REQUIRED`.
2. **Série `BUILD07–BUILD10` (`CONVERGENCE_MATRIX_BUILD01_10_V10.md`)** :
   - `BUILD07` : gouvernance des exécutions (`NATIVE_CALL_OBSERVED` & `NATIVE_REFUSAL_OBSERVED`, `EAH_AND_C132_MISSING / HOLD`).
   - `BUILD08` : intelligence structurelle (`NATIVE_CALL_OBSERVED`, `NOT_GRANTED / HOLD`).
   - `BUILD09` : ingénierie Obsidure (`BUILD09_FOUND`, `DEMONSTRATION_LABORATOIRE_NATIF`, `NOT_APPLIED`).
   - `BUILD10` : convergence constitutionnelle (`NATIVE_BUILD10_NOT_DELIVERED`, `INACCESSIBLE_SOURCE_BUILD10`).
3. **Séries `S19–S22` (`P1_CONSOLIDATION`) & `P1_R08` (`vertical_convergence_v1`)** :
   - Raccordement des articles 18/60 (`F10` checkpoint fractal → gate `S20` `validate_memory_binding`), 65 (`S21` → `C875`) et 73 (`route_incident_review_to_sigma` → `C875`).
   - Extraction de l'épine dorsale transactionnelle (`obsidia_p1_vertical_convergence_v1.py`).
4. **Console V12–V15 (`p1-governance-console-v1`, `FINAL_RECEIPT_V14.json`, `FINAL_RECEIPT_V15.json`)** :
   - V14 : 5 parcours Playwright vérifiés (`A_GMAIL`, `B_WORKFLOW`, `C_ORGANISATION`, `D_FONDATEUR`, `E_OPTIMISATION`), `89/89` pytest PASS.
   - V15 : suppression du laboratoire mock (`mock_test_connector_lab_removed=true`), clients réels `mcp_client_v15.py` (stdio/sse/streamable_http) et `api_client_v15.py` (httpx + OpenAPI 3.x), `55` logos SVG locaux, `13` specs fournisseurs officielles, `94/94` pytest PASS + 5 parcours Playwright.

---

## 3. Architecture : Opérations CLI exposées vs Opérations natives internes

| Catégorie | Opérations / Symboles observés | Statut d'exposition & Mode |
| :--- | :--- | :--- |
| **CLI Admin (`obsidia_product_admin_cli_v1.py`)** | `24` opérations : `overview`, `completeness`, `structure`, `units`, `actors`, `actor`, `roles`, `assignments`, `responsibilities`, `resources`, `missions`, `mission`, `tasks`, `delegations`, `dependencies`, `impacts`, `project-change`, `compare`, `eligibility`, `review`, `explain`, `evidence`, `replay`, `export` | **Exposé CLI** (`READONLY_CONNECTED`) ; refus natif sans mandat (`EXPLICIT_PARENT_MANDATE_REQUIRED`) |
| **CLI Gouvernance & Convergence verticale** | `obsidia_governance_cli_v1.py` (`KX108_ONLY`), `transaction spine` (`obsidia_p1_vertical_convergence_v1.py`) | **Exposé CLI** (`AVAILABLE_READONLY`) |
| **Noyau natif interne (Mémoire & Checkpoints)** | `build_fractal_checkpoint`, `persist_fractal_checkpoint`, `reload_fractal_checkpoint`, `associate_checkpoint` (`F10`), `validate_memory_binding`, `evaluate_memory_operation` (`S20`), `qualify_native_memory_retrieval` | **Natif interne** (non exposé directement comme sous-commande admin) |
| **Noyau natif interne (Autorité, Preuve, Juridiction)** | `resolve_vertical_authority`, `resolve_c655_candidate_authority`, `build_transaction_evidence_spine`, `route_incident_review_to_sigma`, `ObsidiaGovernanceRuntime`, `GuardX108` (`sigma/guard.py`), `C675` Merkle (`audit_merkle_readonly_4a1.py`), `C875` (`obsidia_constitutional_jurisdiction_v1.py`), `obsidia_governed_writer_v1.py` | **Natif interne** (`AVAILABLE_READONLY` ou `HOLD` pour `Writer`, `CONSULTATIVE_ONLY` pour `Sigma`, `NOT_CONNECTED` pour `Ragnarok`) |
| **Traduction & Langage noyau** | `obsidia_ir_l2_v1.py` (`IR L2 / OS Trad`), `obsidia_translation_composition_v1.py`, `ObsidiaKernelLanguageBoundaryV1_1.lean`, `REVERSE_OS_INTERLANGUAGE_CANON_V1` | **Natif interne** (`AVAILABLE_READONLY` / présence contrat vérifiée) |

---

## 4. Organes, moteurs, capacités et maturité multidimensionnelle

| Organe / Moteur | Capacité principale | Maturité historique démontrée | Maturité runtime canonique actuel | Coopération réelle |
| :--- | :--- | :--- | :--- | :--- |
| **Administration & Mandats (`BUILD01–06`)** | 24 commandes CLI, projection, éligibilité, replay | `QUALIFIE` (inclus dans S22 & V15) | `REUNI` *(non rejoué dans Harness)* | Coopère en lecture seule avec `S20/S22` et la console V15 |
| **Convergence verticale (`P1_R08`)** | Autorité verticale, `C655`, preuve transactionnelle | `QUALIFIE` (`S22`: `296` tests + `13` subtests + `18` X143) | `REUNI` *(non rejoué dans Harness)* | Coopère entre `F10`, `S20`, `S21` et `C875` |
| **Console V12–V15 (`p1-governance-console-v1`)** | MCP (`stdio/sse/streamable_http`), API OpenAPI 3.x, 5 parcours UI | `QUALIFIE` (`FINAL_RECEIPT_V15`: `94/94` pytest, 5 Playwright) | `REUNI` *(run P1 actif non interrompu)* | Coopère en lecture seule ; écritures bloquées (`NO_CLIENT_REAL_EFFECT=true`) |
| **Preuves & Juridictions (`C675`, `C875`, `Sigma`)** | Racine Merkle lecture seule, routage Art. 73, avis consultatif | `QUALIFIE` (inclus S22 & `CONNECTED_CAPABILITIES_REPORT`) | `REUNI` | `C875` et `Sigma` coopèrent sur Art. 65/73 ; `Writer` reste en `HOLD` |
| **Gouvernance exécutions & Obsidure (`BUILD07–10`)** | Exécutions natives, structure, `BUILD09`, `BUILD10` | `PARTIEL` (`NATIVE_REFUSAL_OBSERVED`, `BUILD10` inaccessible) | `PARTIEL` | Fonctionnent séparément ou restent en `HOLD` |

---

## 5. Matrice constitutionnelle et métriques disponibles
- **Couverture des 105 articles constitutionnels (`S22_CLOTURE_TECHNIQUE.md` / `P1_R08`)** :
  - `Functionally demonstrated` : **25**
  - `Connected not demonstrated` : **38**
  - `Constituent decision required` : **22**
  - `Documented only` : **10**
  - `External dependency` : **9**
  - `Contract defined` : **1**
  - `Implemented not connected` : **0**
  - `Formally proven` : **0**
- **Benchmark synthétique 150K (`PERFORMANCE_REPORT_150K_V5.md`)** : `150 000` entrées synthétiques chargées en `209,67 ms`, recherche `q=sym_149` (`1 111` résultats) en `13,01 ms`, pagination `0,0 ms`. *Mention explicite du rapport : `is_synthetic_benchmark=true`, `represents_real_capabilities=false`.*

---

## 6. Statut probatoire : historique vs runtime actuel
- **Preuves historiques toujours applicables** :
  - `S22_CLOTURE_TECHNIQUE.md` : **296 tests + 13 subtests PASS** (43 suites P1 + `S20` + `S21/S22`) et **18 PASS** sur 2 suites `X143 S19` (hash `D10-D12` `2334bd6d...`).
  - `FINAL_RECEIPT_V14.json` : **89/89 pytest PASS** (`52,11 s`) + 5 parcours Playwright (`0` erreur console/page).
  - `FINAL_RECEIPT_V15.json` : **94/94 pytest PASS** (`88,67 s`) + 5 parcours Playwright (`0` erreur console/page).
- **Preuves historiques non corroborées sur le runtime canonique Harness actuel** : les `10 810` scénarios recensés dans l'inventaire global n'ont pas été rejoués depuis le Harness afin de respecter l'invariant `OTHER_RUNS_INTERRUPTED=FALSE` pendant le run P1 actif.
- **Ce qui fonctionne séparément vs coopère** : `F10` ↔ `S20` ↔ `S21/C875` ↔ `Console V15` coopèrent de bout en bout en lecture seule (`KX108_ONLY`) ; `Ragnarok` (`NOT_CONNECTED`), `Writer` (`HOLD`) et `BUILD10` (`INACCESSIBLE_SOURCE_BUILD10`) restent isolés ou bloqués.

---

## 7. Limites et obligations restantes
1. `0` article `Formally proven` sur les `105` de la Constitution ; `38` articles connectés mais non démontrés et `22` dépendant d'une décision constituante.
2. `BUILD10` non livré nativement (`INACCESSIBLE_SOURCE_BUILD10`).
3. Qualification autonome post-clôture du run P1 actif requise dans le Harness, sans reclasser à tort les acquis `S22`/`V15` au rang `DECLARE`.
4. `RELEASE=HOLD`, `FREEZE=HOLD`, `VOIE_B=HOLD`, `NO_CLIENT_REAL_EFFECT=true`.
