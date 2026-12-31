# OPERATIONAL-08 — RÉSOLUTION AUTONOME CONTRÔLÉE & REQUALIFICATION INCRÉMENTALE (`0 LLM`)

> **Gouvernance** : `KX108_MUTATION=FALSE`, `BRODY_MUTATION=FALSE`, `OTHER_RUNS_INTERRUPTED=FALSE`, `GLOBAL_CONFIG_MUTATION=FALSE`, `AUTO_REPAIR_METIER=FALSE`, `FORCE_PUSH=FALSE`, `DEPLOYMENT=NONE`, `RELEASE=HOLD`, `FREEZE=PENDING_FOUNDER_AUTHORITY`.

## 1. Résolution & installation contrôlée (`.venv_vision_py311`)
- **Interpréteur isolé** : `Python 3.11.9` (`.venv_vision_py311\Scripts\python.exe`), séparé de `.venv` (`Python 3.14.4`), du Python système, de Jarvis et d'OpenJarvis.
- **Paquets attestés installés (`35` paquets avec dépendances transitives)** : `pillow`, `numpy`, `opencv-python-headless`, `fastapi`, `uvicorn[standard]`, `pydantic`, `httpx`, `requests`, `pyyaml`, `click`, `pytest`, `pytest-asyncio`.
- **Modules locaux résolus sans PyPI** : `65` modules locaux du repo distingués des paquets externes.

## 2. Triage des anomalies & Réactivation incrémentale
- **Anomalies `PC_FIXE`** : `1 417` (`250` défauts fonctionnels triés sans mutation métier, `75` causes indéterminées préservées, `159` interruptions/budgets exclus).
- **Récupération patrimoniale** : `14` sources manquantes consignées dans `queues/PC_FIXE/OP08_patrimonial_recovery_queue.json` (aucune fabrication).
- **Qualifications réactivées (`442` au total, 0 rejeu massif en session)** :
  - `Brody` : `178` réactivées (`62` restant bloquées)
  - `Education` : `104` réactivées (`1` restant bloquée)
  - `World_Physique` : `160` réactivées (`1` restant bloquée)
