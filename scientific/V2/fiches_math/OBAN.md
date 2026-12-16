# OBAN — OBAN — Protocole Anti-Régression

- **type** : protocol
- **status_index** : MISSING_CONTEXT
- **groupe** : CONTEXTE_MANQUANT
- **expression_formelle_index** :
```
-- OBAN : anti_régression
-- Niveau_éthique(t) = score_alignement_éthique à l'instant t
-- OBAN : ∀ t, Niveau_éthique(t+1) ≥ Niveau_éthique(t) - δ
-- Alerte si Niveau_éthique(t) < seuil_éthique_minimal
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Protocole pour s'assurer qu'Obsidia ne développe pas de dérive malveillante et ne régresse pas en dessous de son niveau d'éthique établi. Anti-régression cognitive et éthique. Surveillance continue du niveau éthique d'Obsidia pour détecter toute dérive avant manifestation.
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Protocole_Petri;Gardien_2_Sentinelle;AVDR
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : définition du 'niveau éthique' (comment le mesurer ?) | mécanisme de détection de dérive (quels signaux ?) | protocole d'intervention quand dérive détectée | relation formelle avec le Protocole Petri
- **source_declaree** : algo protocole ect math formalisation obsidure .txt (2026-06-25) — ligne 20775
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : NON_FOURNI_PAR_SOURCE
- **implementation_lean** : NON
- **consommateurs_declares** : AUCUN;OBSIDURE
- **niveau_preuve** : SYMBOLIQUE_SANS_PREUVE
- **utilisable_preuve** : False
- **notes** : MISSING_CONTEXT. OBAN mentionné une seule fois (ligne 20775). Contenu détaillé à chercher dans le reste du document. Anti-régression = propriété complémentaire du Protocole Petri (détection préventive) : OBAN garantit que le niveau éthique ne peut que stagner ou augmenter, jamais régresser.
