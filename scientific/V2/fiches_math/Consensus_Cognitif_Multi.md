# Consensus_Cognitif_Multi — Consensus Cognitif Multi-Agents — CA:Ωⁿ→Ω, BLOCK>HOLD>ALLOW

- **type** : protocol
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- CA : Ωⁿ → Ω
-- d_A = max_{≻}(d₁,...,dₙ)
-- ≻ : BLOCK ≻ HOLD ≻ ALLOW
-- Vc_global = Σᵢ Vc_i
-- ∃i : dᵢ = BLOCK ⟹ d_A = BLOCK
-- Fail-closed : ¬supermajority ⟹ d_A = HOLD
-- Supermajority : |{i : dᵢ = d}| ≥ ⌈3n/4⌉
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Protocole de consensus multi-agents cognitif. CA : Ωⁿ → Ω = agrégation de n observations en une décision collective. Vc_global = Σᵢ Vc_i = valeur cognitive globale = somme des valeurs individuelles. Règle de décision : d_A = max(≻)(d₁,...,dₙ) où ≻ = ordre BLOCK > HOLD > ALLOW (priorité au plus restrictif). Un seul BLOCK suffit pour bloquer le consensus. Propriété : consensus fail-closed — sans supermajorité, HOLD par défaut.
- **signature_lean** :
```
-- def consensus (decisions : List Decision) : Decision :=
--   if decisions.any (· = BLOCK) then BLOCK
--   else if decisions.count (· = ALLOW) ≥ 3 * decisions.length / 4 then ALLOW
--   else HOLD
```
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Proof_of_Governance_Formel;Theoremes_Stabilite_Formels;Valeur_Cognitive_Vc
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : KERNEL_X108;OBSIDURE;LEAN_TLA_PROOF
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : alignement avec Consensus.lean (aggregate4_fail_closed) | définition de n (nombre d'agents)
- **source_declaree** : algo protocole ect math formalisation obsidure .txt — lignes 40800-42000
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : NON_FOURNI_PAR_SOURCE
- **implementation_lean** : OUI
- **consommateurs_declares** : OBSIDURE;KERNEL_X108;OBSIDURE;LEAN_TLA_PROOF
- **niveau_preuve** : SIGNATURE_LEAN_CANDIDATE_NON_COMPILEE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. Consensus_Cognitif_Multi étend Consensus.lean en ajoutant la dimension Vc_global. Le Lean-candidat 'consensus' reproduit aggregate4_fail_closed avec seuil 3/4. Vérifier l'alignement avant toute formalisation.
