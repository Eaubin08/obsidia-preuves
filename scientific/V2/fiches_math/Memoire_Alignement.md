# Memoire_Alignement — Mémoire d'Alignement — Historique Éthique Consultable

- **type** : model
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- Memoire_Alignement : {cas_ethique_i : (situation, décision, trace_raisonnement, timestamp)}
-- Cohérence : ∀ situation s, ∃ cas_i similaire → décision(s) alignée avec décision(cas_i)
-- Évolution admise : décision(s) ≠ décision(cas_i) ssi justification_documentée
-- Lien OBAN : Memoire_Alignement fournie input à OBAN pour calcul Niveau_éthique(t)
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Mémoire des cas éthiques traités par Obsidia, permettant la cohérence dans le temps. Obsidia ne répond pas aux situations éthiques similaires de façon contradictoire : elle consulte son historique des cas résolus pour maintenir une cohérence éthique longitudinale. Garantit que les décisions éthiques d'Obsidia évoluent mais ne régressent pas (lié à OBAN).
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : OBAN;Grimoire_Intentions;AVDR;Retro_Rationalite
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : format de représentation d'un 'cas éthique' (quels champs ?) | algorithme de similarité entre situations éthiques | politique d'accès (qui peut consulter la mémoire d'alignement ?) | mécanisme de justification documentée pour les évolutions de décision
- **source_declaree** : algo protocole ect math formalisation obsidure .txt (2026-06-25) — ligne 21153
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : Grimoire_Intentions
- **implementation_lean** : NON
- **consommateurs_declares** : OBSIDURE;OBSIDURE
- **niveau_preuve** : SYMBOLIQUE_SANS_PREUVE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. Mémoire_Alignement = historique éthique d'Obsidia. Complémentaire du Grimoire_Intentions (qui trace les intentions) : la Mémoire_Alignement trace les décisions et leur cohérence dans le temps. Lien fort avec OBAN (anti-régression éthique) : OBAN utilise cette mémoire pour détecter les dérives. Différent de la Retro_Rationalité (qui explique le raisonnement) : la Mémoire_Alignement stocke les précédents.
