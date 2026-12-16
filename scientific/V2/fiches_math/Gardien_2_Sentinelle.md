# Gardien_2_Sentinelle — Gardien 2 — Sentinelle des Métriques

- **type** : model
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- Gardien_2_Sentinelle : MonitoringExterne
-- Surveillance : {métriques_système} → Alerte | OK
-- Métriques surveillées : coût_inférence, densité_nuage, signal_phéromonique, cohérence Σ(t)
-- Alerte si : métrique hors seuil → signal vers Bloc 2 (AVDR) pour recalibration
-- NE PAS modifier le noyau (kernel_mutation=False)
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Gardien 2 – Sentinelle (distincte du Gardien 1 éthique/alignement). Rôle : veille externe, radar sur les métriques et patterns pour détecter les dérives. S'installe comme gardien périphérique : ne modifie pas le noyau mais filtre et alerte. Ferme la boucle avec Gardien 1 (éthique/alignement interne). Description depuis document : 'Description détaillée, rôle et fonctionnement du gardien 2.' Position dans l'architecture : 'Gardien 2 – Sentinelle apporte un module de veille externe : radar sur les métriques et patterns pour détecter les dérives, ce qui ferme la boucle avec Gardien 1.'
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Gardien_Amont;RC_AK;AVDR;Sigma_t
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : liste complète des métriques surveillées | seuils d'alerte pour chaque métrique | protocole de remontée d'alerte vers AVDR | relation formelle avec Gardien_1 (éthique)
- **source_declaree** : algo protocole ect math formalisation obsidure .txt (2026-06-25) — lignes 9585-9599, 10371-10372
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : Gardien_Amont;PathAdmission
- **implementation_lean** : NON
- **consommateurs_declares** : OBSIDURE;OBSIDURE
- **niveau_preuve** : SYMBOLIQUE_SANS_PREUVE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. Gardien 2 = radar externe, distinct du Gardien 1 (éthique natif). Gardien 1 = alignement interne / principes / AVDR. Gardien 2 = monitoring externe des métriques dérivées. Ne pas confondre avec RC_AK (filtres éthiques) ni Gardien_Amont (seuil amont PathAdmission). Contenu détaillé en attente — uniquement 2 lignes de description dans le fichier à ce stade.
