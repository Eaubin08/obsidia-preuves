# ÉTAT DIRECTEUR — GPS DÉFENSE AVIATION (PREUVE AUDITABLE GNSS)

1. **Objectif initial** : Produire une preuve auditable par GNSS/trajectoire (détection de spoofing, brownout, dérive temporelle et trajectoire) raccordée au noyau de décision.
2. **Historique de construction** : Hackathon `hackathons/nativebuilder-gps-defense`, réconciliation `p76` (`audit_gps_terrain_portable_reconciliation_p76.py`), intégration sous `BRODY_X138/domains/gps`, `connectors/aviation_robo.py`, `runtime_terrain_bank_trading_gps`.
3. **Architecture initiale et actuelle** : Connecteur et paquet décisionnel `domain_packets/gps_defense_aviation_decisional_form_v0.yaml`, schéma `schemas/gps_physical_observation.schema.json`, pont `DOMAIN_BRIDGE_ONLY` vers `/kernel/ragnarok`.
4. **Organes, moteurs et mécanismes** : `aviation_robo.py`, scoring physique (`spoof_score`, `brownout_score`, `time_skew_score`, `trajectory_drift_score`, `source_conflict_score`), stress-test `stress_test_gps_spoofing.py`, pont `test_r6_gps_defense_brody_cognitive_bridge_v0.py`.
5. **Capacités acquises** : Ingestion de traces réelles RINEX (`NOAA`) et RF IQ (`CTTC`), hachage d'état et de route autorisée, détection d'absence de cohérence multi-sources.
6. **Fonctionnement natif** : Pipeline déterministe hors-ligne produisant un `domain_payload` vérifiable et l'évaluant contre le noyau (`/kernel/ragnarok`).
7. **Coopération entre moteurs** : Pont vers `Brody` (`R6 cognitive bridge`) et vers le noyau de décision `P1/ragnarok` (`A_score`, `H_score`, `S`, `T_mean`).
8. **Données, métriques, algorithmes, oracles, familles, dimensions** : `NOAA_NGS_NCN_CORS_RINEX` (`31` satellites, `SNR=0.01`, `spoof_score=0.0`) et `GNSS_SDR_CTTC_2013_04_04_SAMPLE` (`22` satellites, `SNR=0.9212`, `altitude=74.65`, `ground_speed=0.8368`).
9. **Résultats démontrés** : Preuves réelles exécutées (`gps_rinex_noaa_ab02_2026_210_real_result.json` `sha256: 619c48ef...`, `gps_iq_cttc_2013_04_04_recorded_real_rf_result.json` `sha256: a75eb190...`), avec signalement honnête `MULTI_SOURCE_COHERENCE_FAILED` lorsque `inertial_available=false`.
10. **Évolution chiffrée dans le temps** : Du benchmark synthétique (`gps_blind_benchmark_synthetic_result.json`) aux traces RF/RINEX réelles et pont cognitif `R6`.
11. **Maturité par organe, moteur et capacité** : `fonctionnelle=EXECUTE_NATIVEMENT`, `probatoire=EXECUTE_NATIVEMENT` (en attente de source inertielle pour validation multi-sources complète).
12. **Objectifs non atteints, limites et obligations** : Validation multi-sources GNSS + inertiel (`inertial_available=true`, `OBL-GPS-INERTIAL-MULTI-SOURCE`).
13. **Position dans le plan directeur** : En phase de raccordement / qualification terrain (`P04`), sans dépôt GitHub autonome dédié pour le moment (hébergé dans l'écosystème X138/reunification).
