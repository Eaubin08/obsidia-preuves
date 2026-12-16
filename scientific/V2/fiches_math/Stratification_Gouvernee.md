# Stratification_Gouvernee — Stratification Gouvernée — Θ = ΘBLOCK ∪ ΘHOLD ∪ ΘALLOW

- **type** : structure
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- ΘALLOW = {θ : I(θ)=1 ∧ ΔE=ΔC=Vinst=Δτ=F=0}
-- ΘHOLD = {θ : (Δτ>0 ∨ C<C*) ∧ ¬violation_critique}
-- ΘBLOCK = {θ : ΔE>0 ∨ Vinst>0 ∨ ∃i:Iᵢ=0}
-- Partition : Θ = ΘBLOCK ∪ ΘHOLD ∪ ΘALLOW
-- Frontières : {ΔE=0}, {Vinst=0}, {Δτ=0}
-- Hiérarchie : ΘBLOCK ≻ ΘHOLD ≻ ΘALLOW (priorité décisionnelle)
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Partition de l'espace des théories en trois strates décisionnelles. ΘALLOW : théories stables (I=1, ΔE=ΔC=Vinst=Δτ=F=0). ΘHOLD : théories en attente (Δτ>0 ou C<C* sans violation critique). ΘBLOCK : théories bloquées (ΔE>0 ou Vinst>0 ou invariant violé). Frontières : ΔE=0, Vinst=0, Δτ=0 définissent les séparations. Correspondance directe avec la décision BLOCK > HOLD > ALLOW.
- **signature_lean** :
```
-- def classify_theta (w : Omega) : Decision :=
--   if w.dE > 0 || w.Vinst > 0 || w.inv.any (fun b => !b) then BLOCK
--   else if w.dTau > 0 || w.dC > 0 then HOLD
--   else ALLOW
```
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Espace_Invariants_Omega;Geometrie_Theories;Architecture_L_Theta_Omega
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : KERNEL_X108;OBSIDURE;MATH_RESEARCH
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : définition précise de 'violation critique' pour ΘHOLD vs ΘBLOCK
- **source_declaree** : algo protocole ect math formalisation obsidure .txt — lignes 42800-43800
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : NON_FOURNI_PAR_SOURCE
- **implementation_lean** : OUI
- **consommateurs_declares** : OBSIDURE;KERNEL_X108;OBSIDURE;MATH_RESEARCH
- **niveau_preuve** : SIGNATURE_LEAN_CANDIDATE_NON_COMPILEE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. Stratification directement liée au pipeline BLOCK>HOLD>ALLOW du kernel. Lean-candidat : classify_theta (analogue de decision dans Basic.lean mais sur Ω).
