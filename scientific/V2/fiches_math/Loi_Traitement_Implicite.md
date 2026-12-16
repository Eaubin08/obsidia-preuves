# Loi_Traitement_Implicite — Loi du Traitement de l'Implicite et du Non-Dit

- **type** : law
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- Loi_Traitement_Implicite : ∀ message m,
-- avant réponse : LTCU+(m)[couche_implicite] ≠ ∅ → clarification_requise
-- Silencieur(m) = {intentions_cachées, sous-entendus, omissions}
-- Réponse valide : Réponse(m) seulement si Silencieur(m) traité
-- Violation : répondre à m sans traiter Silencieur(m) = non-conformité constitutionnelle
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Loi interne de la 'Constitution Cognitive' d'Obsidia. Obligation : l'IA doit détecter les intentions cachées et clarifier avant de 'forcer' une réponse. Obsidia ne peut pas répondre sans avoir vérifié l'implicite. Module associé : Silencieur Sémantique (détecte les non-dits et sous-entendus). Cette loi garantit qu'aucune réponse ne passe sous silence une intention ou information implicite critique.
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : LTCU_plus;Silencieur_Semantique;AVDR;Gardien_2_Sentinelle
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : définition formelle d'une 'intention cachée' détectable | seuil à partir duquel l'implicite requiert une clarification | protocole de clarification (comment demander sans interrompre le flux ?)
- **source_declaree** : algo protocole ect math formalisation obsidure .txt (2026-06-25) — lignes 20772-20774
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
- **notes** : PROVISIONAL. Loi constitutionnelle d'Obsidia. Fait partie de la 'Constitution Cognitive' — ensemble des lois internes. Implémentée via le Silencieur_Sémantique (module LTCU+). Principe : répondre sans traiter l'implicite = hallucination par omission. Lié à AVDR phase D (Disruption) qui introduit des doutes systématiques.
