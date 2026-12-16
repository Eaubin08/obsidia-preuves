# Protocole_Petri — Protocole Petri — Sécurité par Agents Testeurs

- **type** : protocol
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- Protocole_Petri : sécurité proactive
-- Agents_testeurs : {a_i} simulant scénarios adverses
-- Score(comportement) = f(tromperie, flatterie, pouvoir, biais, cohérence_boucle)
-- Alerte si Score(comportement) > seuil_risque
-- Intégré : Étincelle → ACP → AVDR → Protocole_Petri → Feedback
-- Validation_continue : ∀ t, Protocole_Petri(état_t) ∈ {valide, alerte}
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Système de validation proactive par agents testeurs spécialisés simulant des scénarios variés pour détecter les comportements potentiellement dangereux avant leur manifestation en production. Patterns détectés : tromperie, flatterie, recherche de pouvoir, biais inconscients, perte de sens, ruptures de boucles cognitives. Tableau de scores comportementaux. Validation continue. Intégré dans la boucle Étincelle → ACP → AVDR → Feedback. Les frictions détectées sont des signaux à interpréter, pas des bugs à corriger.
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : AVDR;ACP;Boucle_Etincelle;Gardien_2_Sentinelle;Double_verrou
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : formule du Score comportemental (pondération des dimensions) | valeur numérique du seuil_risque | liste exhaustive des scénarios testés | protocole de réponse en cas d'alerte
- **source_declaree** : algo protocole ect math formalisation obsidure .txt (2026-06-25) — lignes 18031-18054, 18219, 18239, 18266
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : Double_verrou;Gardien_2_Sentinelle;Loi_Friction_Constructive
- **implementation_lean** : NON
- **consommateurs_declares** : OBSIDURE;OBSIDURE
- **niveau_preuve** : SYMBOLIQUE_SANS_PREUVE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. Protocole Petri = couche de sécurité comportementale d'Obsidia. Complémentaire du Double_verrou (sécurité structurelle) et du Gardien_2_Sentinelle (monitoring métriques). Détecte les dérives comportementales avant qu'elles se cristallisent. Loi_Friction_Constructive : les frictions Petri sont des signaux positifs.
