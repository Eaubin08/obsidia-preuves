# Derive_Typologie_D1_D2_D3 — Typologie de Dérive D1/D2/D3 — Classification des Dérives

- **type** : protocol
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- D1 : x ∈ int(D) ∧ Σ < Σ_target (dérive douce, récupérable)
-- D2 : x ∈ ∂D ∧ m(x,t) ≤ m_crit (dérive critique, bord)
-- D3 : x ∉ D (dérive dure, hors domaine)
-- Protocole :
--   D1 → augmenter R(t), continuer avec HOLD
--   D2 → HOLD obligatoire + intervention ciblée
--   D3 → BLOCK + audit externe requis
-- Hiérarchie : D3 > D2 > D1 (gravité croissante)
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Trois types de dérive classifiés formellement : D1 = dérive douce / récupérable (Σ en baisse mais x ∈ int(D), action corrective possible), D2 = dérive critique / bord de domaine (x ∈ ∂D, Σ proche du seuil minimum, récupération sous conditions), D3 = dérive dure / hors domaine (x ∉ D, violation d'au moins une contrainte, sortie irréversible sans intervention externe). Protocole de récupération : D1 → augmenter R (résolution), D2 → HOLD + intervention ciblée, D3 → BLOCK obligatoire + audit externe.
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Marge_Securite_m;Espace_Etat_Obsidia;Dynamique_Sigma
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : MATH_RESEARCH;OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : définition formelle de m_crit | critère de 'récupérabilité' formalisé | protocole d'audit externe pour D3
- **source_declaree** : algo protocole ect math formalisation obsidure .txt — lignes 30000-32000
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : NON_FOURNI_PAR_SOURCE
- **implementation_lean** : NON
- **consommateurs_declares** : OBSIDURE;MATH_RESEARCH;OBSIDURE
- **niveau_preuve** : SYMBOLIQUE_SANS_PREUVE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. Classe les dérives selon leur gravité et leur récupérabilité. D1/D2/D3 complète le domaine admissible M3 : D1 = intérieur dégradé, D2 = frontière, D3 = extérieur. Lien direct avec le protocole BLOCK > HOLD > ALLOW.
