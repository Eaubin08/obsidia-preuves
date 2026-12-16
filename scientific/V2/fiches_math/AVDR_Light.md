# AVDR_Light — AVDR Light — Cycle Cognitif Simplifié MVP

- **type** : protocol
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- AVDR_Light(message) : A → V → D → R → réponse_finale
-- A (Action) : générer réponse_initiale = LLM(message)
-- V (Vérification) : vérifier {cohérence_logique_basique, intention_respectée, filtre_éthique_léger}
-- D (Debug) : si V échoue → ajuster(réponse_initiale) ou régénérer
-- R (Révision) : valider réponse_finale → envoyer
-- Garde : AVDR_Light ⊂ AVDR (sous-ensemble sans les 5 modules complets)
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Version allégée du protocole AVDR, adaptée pour un MVP ou une implémentation rapide. Cycle simplifié en 4 étapes : (1) Action — génération d'une réponse initiale, (2) Vérification — évaluation selon règles simples (cohérence logique basique, respect de l'intention, filtre éthique léger), (3) Debug — ajustement ou annotation si problème détecté, (4) Révision — validation/amélioration finale avant envoi. Ce loop assure une auto-correction minimale sans exiger tout le protocole AVDR complexe. Référencé dans 'CARTE B14 – Debug Symbolique & AVDR Light'.
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : AVDR;LTCU_plus;ObsidiaSeed
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : critères précis de la Vérification (quelles règles minimales ?) | seuil de déclenchement du Debug (combien d'erreurs tolérées ?) | relation formelle AVDR_Light ↔ AVDR (quels modules sont omis ?)
- **source_declaree** : algo protocole ect math formalisation obsidure .txt (2026-06-25) — lignes 21590-21597, 21802
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : NON_FOURNI_PAR_SOURCE
- **implementation_lean** : NON
- **consommateurs_declares** : OBSIDURE;OBSIDURE
- **niveau_preuve** : SYMBOLIQUE_SANS_PREUVE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. AVDR_Light = sous-ensemble opérationnel d'AVDR pour démo/MVP. Cycle A→V→D→R vs AVDR complet (Adaptation/Observation→Validation→Disruption→Réintégration). La nomenclature AVDR_Light utilise 'Action/Vérification/Debug/Révision' pour les 4 mêmes phases. Référence externe : 'CARTE B14 – Debug Symbolique & AVDR Light' (document Google Docs). Utilisé dans le pipeline MVP ObsidiaSeed : étape 3 du pipeline 5-étapes.
