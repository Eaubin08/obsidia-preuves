# DecisionTicket_Formel — DecisionTicket Formel — Chaîne de Hachage des Décisions

- **type** : protocol
- **status_index** : CANONICAL_CANDIDATE
- **groupe** : CANDIDAT_CANONIQUE_NON_DEMONTRE
- **expression_formelle_index** :
```
-- Ticket = (id, a, t, c, i, δτ, r, hprev, h)
-- h := Hash(id, a, t, c, i, δτ, r, hprev)
-- Chaîne : hₖ = H(Tₖ || hₖ₋₁)
-- Invariant : hprev(n) = h(n-1)
-- Validité : Valid(T) ↔ h = Hash(id,a,t,c,i,δτ,r,hprev)
-- Intégrité chaîne : ∀k : hprev(Tₖ) = h(Tₖ₋₁)
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Structure formelle d'un ticket de décision avec chaîne cryptographique. Ticket = (id, a, t, c, i, δτ, r, hprev, h). Champs : id = identifiant unique, a = action, t = timestamp, c = score cohérence, i = vecteur invariants, δτ = dérive temporelle, r = résultat (ALLOW/HOLD/BLOCK), hprev = hash ticket précédent, h = hash courant. Calcul : h = Hash(id, a, t, c, i, δτ, r, hprev). Chaîne : hₖ = H(Tₖ || hₖ₋₁). Traçabilité : hprev(n) = h(n-1) — propriété de chaîne vérifiable.
- **signature_lean** :
```
-- structure DecisionTicket where
--   id : String; action : Action; timestamp : Time
--   coherence : Float; invariants : List Bool
--   delta_tau : Float; result : Decision
--   h_prev : Hash; h : Hash
-- def valid_ticket (t : DecisionTicket) : Bool :=
--   t.h = hash (t.id, t.action, t.timestamp, t.coherence, t.invariants, t.delta_tau, t.result, t.h_prev)
```
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Proof_of_Governance_Formel;Espace_Invariants_Omega
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : KERNEL_X108;OBSIDURE;LEAN_TLA_PROOF
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : fonction Hash concrète (SHA-256 ou autre ?) | type Action et Decision (alignement avec kernel ?)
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
- **notes** : CANONICAL_CANDIDATE. DecisionTicket est la primitive d'auditabilité d'Obsidia. La chaîne hprev(n)=h(n-1) garantit la traçabilité sans confiance. Lien avec SystemModel.lean (P17_AuditGrowth). Lean-candidat : valid_ticket + chain_integrity.
