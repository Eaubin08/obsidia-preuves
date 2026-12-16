# Architecture_DualLayer — Architecture Dual-Layer — FA(FB(s)) : Souverain sur Exploration

- **type** : protocol
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- FA : S → S  (filtre souverain)
-- FB : S → S  (exploration)
-- Composition : FA ∘ FB  (ordre fixe)
-- FA(FB(s)) : appliquer FB puis filtrer par FA
-- Priorité : FA peut rejeter tout résultat de FB
-- ¬commutativité : FA(FB(s)) ≠ FB(FA(s)) en général
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Architecture à deux couches : FA(FB(s)). FA = filtre souverain (gouvernance, invariants, décision finale), FB = couche d'exploration (génération de candidats, créativité, hypothèses). FA a priorité absolue sur FB. Propriété : FA(FB(s)) ≠ FB(FA(s)) en général — l'ordre est fixe. FA peut bloquer toute sortie de FB. Correspond à : OS4/OS3 (FA) sur OS2/OS1 (FB).
- **signature_lean** :
```
-- def composed_filter (s : State) : State := FA (FB s)
-- theorem FA_dominates (s : State) : valid (composed_filter s) → valid (FA (FB s))
```
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Fractalite_OS0_OS4;Gouvernance_ExAnte;Chaine_Causale_Complete
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : OBSIDURE;KERNEL_X108
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : définition formelle de FA et FB | preuve que FA∘FB préserve les invariants
- **source_declaree** : algo protocole ect math formalisation obsidure .txt — lignes 44500-46000
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : NON_FOURNI_PAR_SOURCE
- **implementation_lean** : OUI
- **consommateurs_declares** : OBSIDURE;OBSIDURE;KERNEL_X108
- **niveau_preuve** : SIGNATURE_LEAN_CANDIDATE_NON_COMPILEE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. Architecture Dual-Layer = séparation souveraineté/exploration. FA = gouvernance (ne peut pas être contournée), FB = créativité (filtrée par FA). Lean-candidat : FA_dominates.
