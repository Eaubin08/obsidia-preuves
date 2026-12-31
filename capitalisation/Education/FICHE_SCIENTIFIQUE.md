# FICHE SCIENTIFIQUE — CHANTIER ÉDUCATION (`WP30000 BIS`)

> **Statut du document** : Rectification approfondie (intégration des preuves causales et de non-régression `R00`).  
> **Périmètre patrimonial** : `86 357` fichiers (`32 947` SHA-256 uniques, `53 410` doublons, `3 323,79 Mo`), `16 214` fichiers code, `5 928` fichiers de tests, `55 099` scénarios recensés.

---

## 1. Objectif initial du chantier
Concevoir un moteur d'apprentissage et de mémoire expérientielle (`WP30000 BIS`) capable d'enregistrer des expériences causales, de les rappeler sélectivement via un gate mémoriel et de démontrer un gain mesurable sur des tâches d'entraînement et d'examen sans régression familiale ni visuelle.

---

## 2. Historique de construction et preuves authentiques (`OBSIDIA_WP_EDUCATION_R00_20261224`)
1. **Noyau fixe vs GitHub seul (`REGRESSION_RESULTS.json`)** :
   - `WP30000 BIS noyau fixe` : `27` tests (`1` échec initial dû aux fins de ligne CRLF, corrigé → `2/2` PASS).
   - `WP30000 BIS GitHub seul` : `27` tests (`3` échecs identifiés car le répertoire `DIAG` des `87` expériences est absent sur GitHub).
   - `Cycle familial` : **2/2 PASS**.
   - `Mémoire` : **25/25 PASS**.
   - `F7 et reconnexion visuelle` : **5** tests (`PASS != causalité` explicitement consigné).
2. **Audit causal mémoire / temps / rappel (`MEMORY_TIME_AND_RECALL_AUDIT.md`)** :
   - **Sans mémoire** : `41/54` en TRAIN, `8/32` en examen.
   - **61 expériences + gate** : `48/54` en TRAIN, `11/32` en examen.
   - **87 expériences sans gate** : `52/54` en TRAIN, `9/32` en examen.
   - **87 expériences + gate** : **54/54** en TRAIN (`100 %`), `9/32` en examen (plafond oracle constaté : `17/32`).
   - **Branche locale `edu`** : **64/64 `HOLD`** (gouvernance fail-closed préservée).
   - **Mémoire fractale** : statut explicite `HOLD_SPECIFICATION_NOT_IMPLEMENTED`.

---

## 3. Organes, capacités et maturité multidimensionnelle

| Organe / Mécanisme | Résultat expérimental / Test | Maturité historique démontrée | Maturité runtime canonique actuel | Coopération / Limite |
| :--- | :--- | :--- | :--- | :--- |
| **Mémoire expérientielle & Gate (`WP30000 BIS`)** | `25/25 PASS` ; TRAIN `41/54 → 54/54` avec `87 exp + gate` | `QUALIFIE` *(sur archives `R00` locales)* | `REUNI` *(en attente de rejeu `55 099`)* | Le gate est déterminant pour atteindre `54/54` en TRAIN ; gain examen modéré (`8/32 → 11/32` max) |
| **Cycle familial** | `2/2 PASS` | `QUALIFIE` | `REUNI` | Isolé et stable sur `R00` |
| **Reconnexion visuelle (`F7`)** | `5` tests (`PASS != causalité`) | `EXECUTE_NATIVEMENT` *(non causal)* | `REUNI` | Avertissement explicite contre l'assimilation entre test passant et causalité |
| **Gouvernance `edu` & Mémoire fractale** | `64/64 HOLD` ; `HOLD_SPECIFICATION_NOT_IMPLEMENTED` | `BLOQUE_FAIL_CLOSED` | `CONSERVE` | Mémoire fractale non implémentée ; gouvernance `HOLD` active |

---

## 4. Statut probatoire : historique vs runtime actuel
- **Preuves historiques toujours applicables** : `REGRESSION_RESULTS.json` (`Mémoire 25/25`, `Cycle familial 2/2`, `noyau fixe 2/2` post-CRLF) et `MEMORY_TIME_AND_RECALL_AUDIT.md` (`54/54` TRAIN, `64/64 HOLD`).
- **Preuves non corroborées sur le runtime actuel / divergences** :
  - Écart GitHub vs local : `DIAG` (`87` expériences) absent sur GitHub (`3` échecs sur `27`).
  - `55 099` scénarios recensés sans plafond sur les `86 357` fichiers (`32 947` uniques) restent à passer par la file autonome de qualification.

---

## 5. Limites et obligations restantes
1. Exécuter la campagne autonome sur les `55 099` scénarios sans plafond arbitraire.
2. Implémenter ou clôturer formellement la spécification `HOLD_SPECIFICATION_NOT_IMPLEMENTED` de la mémoire fractale.
3. Réconcilier les `87` expériences `DIAG` manquantes sur le dépôt GitHub.
4. Maintenir la distinction scientifique stricte entre score TRAIN (`54/54`), rappel examen (`9/32`–`11/32`, plafond oracle `17/32`) et causalité (`F7`).
