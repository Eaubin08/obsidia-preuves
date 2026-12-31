# FICHE SCIENTIFIQUE — CHANTIER OBSIDURE

> **Statut du document** : Rectification approfondie (périmètre indépendant conservé, relations avec Brody et P1 documentées).  
> **Périmètre patrimonial** : `9 624` fichiers (`7 455` SHA-256 uniques, `2 169` doublons, `375,95 Mo`), `2 700` fichiers code, `994` fichiers de tests, `13 228` scénarios recensés.

---

## 1. Objectif initial et positionnement indépendant
Construire les organes linguistiques, grammaticaux, de représentation du sens et de traduction réversible (`IR L2 / OS Trad`), tout en conservant **Obsidure comme périmètre indépendant** (`OBSIDURE_SOVEREIGNTY=NONE` dans P1) et en documentant ses ponts contrôlés vers `Brody` et `P1`.

---

## 2. Historique de construction et sources authentiques
1. **Dépôt et réconciliation (`Eaubin08/obsidia-obsidure`)** : branche `reconciliation/fixe-20261202` (commit `7c6d25e2`), traces de provenance `_provenance_T93..T95`, préconditions `X108_CREATE_PRE`.
2. **Pont avec `P1` (`BUILD09`)** : dans `CONVERGENCE_MATRIX_BUILD01_10_V10.md`, l'ingénierie Obsidure apparaît au statut `BUILD09_FOUND` — `DEMONSTRATION_LABORATOIRE_NATIF (NOT_APPLIED)` et `NOT_GRANTED / HOLD`.
3. **Pont avec `P1` (`CONNECTED_CAPABILITIES_REPORT.md`)** : `IR L2 (OS Trad)` (`obsidia_ir_l2_v1.py`), `obsidia_translation_composition_v1.py` et `REVERSE_OS_INTERLANGUAGE_CANON_V1` sont raccordés en mode `AVAILABLE_READONLY`.
4. **Pont avec `Brody` (`BRODY_X138`)** : route dédiée `apps.obsidia_api.routes.translation` vérifiée `PASS` (`1` dépendance transitive) dans `audit_regression_report.json`, ainsi que `OS_TRAD_REVERSE_IR_DISCOVERY_REPORT.md` / `OS_TRAD_REVERSE_IR_UI_REPORT.md` dans `obsidia-workbench`.

---

## 3. Organes, capacités et maturité multidimensionnelle

| Organe / Pont | Capacité | Maturité historique démontrée | Maturité runtime canonique actuel | Coopération réelle |
| :--- | :--- | :--- | :--- | :--- |
| **Moteurs linguistiques & grammaire (`obsidia-obsidure`)** | Analyse grammaticale, structuration du sens, provenance `T93..T95` | `EXECUTE_NATIVEMENT` *(provenances & `X108_CREATE_PRE`)* | `REUNI` *(non exécuté localement depuis Harness)* | Indépendant ; raccordé via `IR L2` et routes de traduction |
| **IR L2 / OS Trad (`obsidia_ir_l2_v1.py`)** | Encodage / décodage réversible inter-langages | `QUALIFIE_LECTURE_SEULE` *(dans P1 & Brody API)* | `REUNI` | Coopère en lecture seule avec `P1` et `obsidia-workbench` |
| **Ingénierie `BUILD09` (`build09_obs...`)** | Démonstration laboratoire natif dans `p1_governance_console` | `DEMONSTRATION_LABORATOIRE_NATIF` (`NOT_APPLIED`) | `BLOQUE_HOLD` | Présent dans `P1` mais non activé (`NOT_GRANTED / HOLD`) |
| **Pont `Brody ↔ Obsidure`** | `apps.obsidia_api.routes.translation` (`1` transitive) | `QUALIFIE` (`audit_regression_report.json`: `PASS`) | `REUNI` | Coopère via la route `translation` sans transfert de souveraineté |

---

## 4. Statut probatoire : historique vs runtime actuel
- **Preuves historiques applicables** :
  - Route `translation` `PASS` dans `BRODY_X138` (`audit_regression_report.json`).
  - Présence et raccordement lecture seule de `IR L2` et `REVERSE_OS_INTERLANGUAGE_CANON_V1` dans `P1` (`CONNECTED_CAPABILITIES_REPORT.md`).
  - Traces historiques `_provenance_T93..T95` et branche `reconciliation/fixe-20261202` (`7c6d25e2`).
- **Preuves non corroborées localement** : les `13 228` scénarios recensés sur le patrimoine Obsidure n'ont pas encore été exécutés par une campagne autonome dédiée du Harness.
- **Séparation des responsabilités** : aucune fusion avec Brody ni transfert de souveraineté (`BRODY_SOVEREIGNTY=NONE`, `OBSIDURE_SOVEREIGNTY=NONE`).

---

## 5. Limites et obligations restantes
1. Lancer la campagne autonome sur les `13 228` scénarios recensés (autorisée car aucun run actif bloquant déclaré sur ce périmètre).
2. Maintenir `BUILD09` en `HOLD` tant qu'aucun mandat constitutionnel explicite n'autorise son application.
3. Vérifier la synchronisation complète entre les dépôts `obsidia-obsidure` et les archives des deux machines.
