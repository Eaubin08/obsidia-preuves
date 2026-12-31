# FICHE SCIENTIFIQUE — GPS DÉFENSE AVIATION

> **Statut du document** : Rectification approfondie (intégration intégrale de `CLAIM_MATRIX.md`, `REAL_GNSS_CLOSURE_REPORT.md` et des captures `NOAA RINEX`, `CTTC I/Q` et `FGI-SpoofRepo`).  
> **Périmètre patrimonial** : hébergé dans `BRODY_X138` (`hackathons/nativebuilder-gps-defense`, `artifacts/gps_*`, `schemas/gps_physical_observation.schema.json`, `tests/stress_test_gps_spoofing.py`) sous contrat `CONTRACT: DOMAIN_BRIDGE_ONLY`.

---

## 1. Objectif initial du chantier
Construire une chaîne de preuve auditable pour signaux GNSS / RF en environnement critique (défense / aviation), capable de qualifier des observations physiques réelles avant tout passage devant la gouvernance `P3-05` / `P4-20` et `X-108` (`decision_authority=KX108_ONLY`), sans jamais laisser la périphérie physique décider elle-même d'un verdict de vol.

---

## 2. Chaîne architecturale et frontière d'autorité
1. **Enveloppe physique** : `schemas/gps_physical_observation.schema.json`.
2. **Physical Reality Gate** : `hackathons/nativebuilder-gps-defense/physical_signal_periphery.py` — classe l'observation en `AUTHENTICATED`, `DEGRADED`, `UNKNOWN` ou `REJECTED` avec `emits_verdict=false`.
3. **Pont domaine (`DOMAIN_BRIDGE_ONLY`)** : `DomainState GPS` → `P3-05` → preuve `P4-20` → requête HTTP `POST /kernel/ragnarok` vers `X-108` live (`HTTP 200`) → reçu `HOLD` (`UNKNOWNS_OR_CONFIDENCE_LOW`).

---

## 3. Résultats effectivement démontrés (`CLAIM_MATRIX.md` — `2026-08-03`)
Statut global officiel de la matrice : **`PASS_FGI_HOSTILE_RF_NAV_PVT_PARTIAL_TEMPORAL_CHAIN`**.

| Niveau de preuve / Corpus | Données & Mesures observées | Décision X-108 & Statut |
| :--- | :--- | :--- |
| **`RECORDED_REAL_GNSS` (NOAA / NGS `AB02`)** | `31` satellites, `5 760` époques, `SNR=0.01`, `spoof_score=0.0`, RINEX SHA `c81c0c78...`, `synthetic=false` | `HTTP 200` → **`HOLD`** (`MULTI_SOURCE_COHERENCE_FAILED`, `inertial_available=false`) — **`PASS_REAL`** |
| **`RECORDED_REAL_RF` (CTTC `2013-04-04` I/Q)** | `22` satellites, `SNR=0.9212`, `altitude=74.65`, `ground_speed=0.8368`, traité par `GNSS-SDR` | `HTTP 200` → **`HOLD`** (`inertial_available=false`) — **`PASS_REAL`** |
| **Corpus hostile officiel (`FGI-SpoofRepo`)** | Décodé via `FGI-GSRx` jusqu'à `NAV/PVT` avant et après l'instant d'attaque `135 s` (`temporal_comparison.json`) | `HTTP 200` → **`HOLD`** — **`PARTIAL_NAV_PVT` / `PARTIAL_TEMPORAL_DIVERGENCE`** |
| **Matériel passif temps réel (`gps_live_passive_status.json`)** | Aucun récepteur GNSS/SDR local confirmé | **`BLOCKED`** *(non simulé)* |
| **Clôture formelle Lean `L-02/L-06`** | Cartographie documentée (`GPS_PHYSICAL_TO_LEAN_FUTURE_BRIDGE.md`) | **`BLOCKED_PROTECTED`** *(travail futur)* |

---

## 4. Organes, maturité et séparation des responsabilités
- **Maturité historique démontrée** : **`EXECUTE_NATIVEMENT`** sur données physiques réelles enregistrées (NOAA RINEX, CTTC I/Q via GNSS-SDR, FGI hostile RF via FGI-GSRx) avec traversée complète jusqu'à `X-108` live (`HTTP 200`).
- **Maturité runtime canonique actuel** : **`REUNI / EN_ATTENTE_SOURCE_INERTIELLE`** (le pont est présent et raccordé, mais ne peut pas émettre `ALLOW` sans source inertielle/radar indépendante).
- **Interdictions explicites de la `CLAIM_MATRIX.md`** :
  - *Aucune* revendication de résistance au spoofing (`TEXBAT / OAKBAT / FGI` : `FALSE`) car le `HOLD` provient de l'absence de corroboration multi-sources, non d'un code raison de spoofing validé.
  - *Aucune* certification RF de production (`BLOCKED`).

---

## 5. Limites et obligations restantes
1. Raccorder une source inertielle / radar indépendante pour lever `MULTI_SOURCE_COHERENCE_FAILED` (`inertial_available=false`).
2. Valider un code de raison de spoofing spécifique (au-delà du `HOLD` par défaut) sur la divergence temporelle post-`135 s` FGI.
3. Clore la passerelle formelle protégée Lean `L-02/L-06` lorsque l'autorité constituante l'autorisera.
