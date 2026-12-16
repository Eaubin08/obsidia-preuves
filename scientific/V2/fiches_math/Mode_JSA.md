# Mode_JSA — Mode JSA — Juste Savoir et Aider (Aide Proactive Contextualisée)

- **type** : concept
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- Mode_JSA : actif ssi consentement_utilisateur = True
-- Observation : contexte = {fenêtre_active, inactivité_détectée, session_active}
-- Condition aide proactive : JSA_trigger(contexte) → aide_candidate
-- Filtre : aide_candidate validée par AVDR_Light avant proposition
-- Modes possibles : {coach_actif, observateur_silencieux, ...}
-- Règle : Mode_JSA ne collecte aucune donnée sans consentement_utilisateur
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Mode de fonctionnement d'Obsidia permettant l'observation du contexte de l'utilisateur (fenêtre active, inactivité, etc.) avec permission, pour proposer de l'aide proactive. 'Juste Savoir et Aider' : Obsidia n'intervient que quand elle peut vraiment aider, sans intrusion. Permet à Obsidia d'agir comme un copilote intelligent au quotidien : reformuler un texte en temps réel, suggérer une action dans un logiciel ouvert, alerter en cas d'erreur. Déclenché uniquement avec consentement utilisateur explicite.
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : AVDR_Light;Console_Vivante;Loi_Traitement_Implicite
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : définition des triggers JSA (quels signaux contextuels déclenchent l'aide ?) | mécanisme de consentement (explicite à chaque session ou persistant ?) | liste des modes possibles (coach actif vs observateur silencieux) | protocole de respect de la vie privée (quelles données observées, lesquelles ignorées ?)
- **source_declaree** : algo protocole ect math formalisation obsidure .txt (2026-06-25) — ligne 21661
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : AVDR_Light;Loi_Traitement_Implicite
- **implementation_lean** : NON
- **consommateurs_declares** : OBSIDURE;OBSIDURE
- **niveau_preuve** : SYMBOLIQUE_SANS_PREUVE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. Mode_JSA = interface proactive d'Obsidia. Conçu pour la Console Vivante (interface unifiée d'Obsidia). Principes clés : consentement explicite requis, aide minimale et pertinente ('juste ce qu'il faut'), modes configurables par l'utilisateur. Lié à la Loi_Traitement_Implicite : Mode_JSA opère précisément sur la détection de l'implicite contextuel (inactivité = signal d'aide potentielle, etc.).
