# SYNTHÈSE COMPARATIVE GLOBALE DES CHANTIERS OBSIDIA

> **Règle de lecture** : Cette synthèse distingue systématiquement la **maturité historique démontrée** (d'après les preuves authentiques de chaque chantier) de la **maturité sur le runtime canonique Harness actuel**, afin de ne jamais dégrader une capacité prouvée en `DECLARE` par simple absence de rejeu local.

| Périmètre | Question / Mission | Contenus uniques (SHA-256) | Scénarios recensés | Preuves historiques authentiques disponibles | Maturité historique démontrée | Statut runtime Harness actuel | Limite / Prochaine étape |
| :--- | :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| **Harness_Inter_IA** | Orchestrer, qualifier et transporter LOT01–26 sans LLM | 69 *(2 118 ref. scellées)* | 142 | **142/142 PASS** (`CAMP-LOT13-...-0fee59`) ; `obsidia-harness-inter-ia` (`737b0a8b`) | `QUALIFIE` | `QUALIFIE` | Validation physique PC fixe & Freeze fondateur |
| **P1** | Gouverner (`KX108_ONLY`), Constitution 105 art. & Console V15 | 5 004 | 10 810 | `S22`: **296 tests + 13 subtests PASS**, `18` X143 PASS, `25/105` art. démontrés ; `V15`: **94/94 pytest PASS** + 5 Playwright ; `24` ops CLI + `spine` | `QUALIFIE` | `REUNI` *(run actif protégé)* | Rejeu autonome post-clôture ; `38` art. connectés à démontrer ; `BUILD10` absent |
| **Brody** | Comprendre (cognition, mémoire, monde physique `X138`) | 15 634 | 18 184 | `audit_regression_report.json`: **21/21 routes API PASS** (`readonly=true`, `KX108_ONLY`) + ponts terrain | `QUALIFIE_PARTIEL` | `REUNI` *(run actif protégé)* | Rejeu autonome post-clôture des `18 184` scénarios |
| **Obsidure** | Langage, grammaire, `IR L2 / OS Trad` & pont Brody | 7 455 | 13 228 | `obsidia-obsidure` (`7c6d25e2`), `_provenance_T93..T95`, route `translation` PASS dans Brody, `IR L2` lecture seule dans P1 | `EXECUTE_NATIVEMENT` | `REUNI` *(non corroboré localement)* | Campagne autonome sur `13 228` scénarios ; `BUILD09` reste `HOLD` |
| **Éducation** | Apprendre de l'expérience (`WP30000 BIS`, rappel causal) | 32 947 *(86 357 fichiers)* | 55 099 | `REGRESSION_RESULTS.json` (Mémoire **25/25**, Cycle **2/2**, noyau fixe **2/2**) ; `MEMORY_TIME_AND_RECALL_AUDIT.md` (TRAIN **54/54**, **64/64 HOLD**) | `QUALIFIE_PARTIEL` | `REUNI` *(rejeu à lancer)* | Campagne `55 099` scénarios ; `DIAG` (`87` exp.) absent sur GitHub ; mémoire fractale `HOLD_SPECIFICATION_NOT_IMPLEMENTED` |
| **Universal_World_Graph** | Acquérir & organiser le savoir (`V0.15` → `V0.96`) | 2 900 *(6,63 Go)* | 673 | `V0.15`: `98` capacités, pipeline 5 étapes (`72` `native_memory`) ; `V0.96`: `208 290` nœuds, `207 712` relations, `480` tests hist. | `QUALIFIE_PARTIEL` | `REUNI` *(rejeu à lancer)* | Campagne `673` scénarios ; `anti_ouroboros` `PARTIAL` ; `V0.11` sans faits empiriques externes |
| **GPS_Defense_Aviation** | Preuve auditable GNSS/RF (`DOMAIN_BRIDGE_ONLY`) | *(dans X138)* | *(stress / r6)* | `CLAIM_MATRIX.md`: `NOAA RINEX` (`31` sat.), `CTTC I/Q` (`22` sat. GNSS-SDR), `FGI` RF hostile (`135 s` FGI-GSRx) → `X-108` HTTP `200` `HOLD` | `EXECUTE_NATIVEMENT` | `REUNI` *(attente inertiel)* | Source inertielle absente (`MULTI_SOURCE_COHERENCE_FAILED`) ; matériel passif & Lean `L-02/L-06` bloqués |

---

## Synthèse transversale : Acquis vs Séparé vs Coopérant
1. **Ce qui coopère réellement** :
   - **Dans P1** : `F10` (checkpoints fractals) ↔ `S20` (gate mémoire) ↔ `S21/C875` (juridictions) ↔ `GuardX108` (consultatif) ↔ `Console V15` (`MCP`/`OpenAPI` réel) en lecture seule sous `KX108_ONLY`.
   - **Entre chantiers** : `Obsidure` (`IR L2 / translation`) ↔ `Brody` (`obsidia_api.routes.translation`) et `P1` (`AVAILABLE_READONLY`) ; `GPS` (`Physical Reality Gate` / `P3-05` / `P4-20`) ↔ `X-108` (`POST /kernel/ragnarok` live `HTTP 200` `HOLD`).
2. **Ce qui fonctionne uniquement séparément** :
   - `Éducation` (`WP30000 BIS`) et `Universal World Graph` (`V0.15`/`V0.96`) ont leurs propres runtimes et preuves mais ne sont pas encore rejoués dans le cycle continu du Harness.
   - `P1` `BUILD09` (Obsidure) et `ObsidiaGovernedWriter` restent en `HOLD` ; `Ragnarok` dans `P1` console est `NOT_CONNECTED`.
3. **Invariant commun préservé** : aucun chantier ne contourne `KX108_ONLY` (`RELEASE=HOLD`, `FREEZE=HOLD`, `DEPLOYMENT=NONE`, `BRODY_MUTATION=FALSE`, `KX108_MUTATION=FALSE`).
