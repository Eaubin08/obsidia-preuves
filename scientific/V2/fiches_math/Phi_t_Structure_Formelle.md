# Phi_t_Structure_Formelle — Φ(t) — Structure Formelle du Graphe de Sens (M2 FULL)

- **type** : structure
- **status_index** : CANONICAL_CANDIDATE
- **groupe** : CANDIDAT_CANONIQUE_NON_DEMONTRE
- **expression_formelle_index** :
```
-- Φ(t) = (V, E, τ, w)
-- T_Φ := Σ_{e∈E} max(0, -w(e))
-- Σ := 1 / (1 + T_Φ)
-- Lemme Φ1 : T_Φ ≥ 0
-- Lemme Φ2 : Σ ∈ (0, 1]
-- Lemme Φ3 : ajouter e avec w(e) < 0 ⇒ T_Φ' > T_Φ ⇒ Σ' < Σ
-- Lemme Φ4 : supprimer e avec w(e) < 0 ⇒ T_Φ' < T_Φ ⇒ Σ' > Σ
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Structure formelle complète de Φ(t) = (V, E, τ, w). V = nœuds (concepts, entités, propositions), E ⊆ V×V = arêtes (relations), τ : E→Types (type de relation), w : E→ℝ (poids sémantique, négatif = contradiction). Tension structurelle : T_Φ = Σ max(0, -w(e)) pour e∈E. Cohérence dérivée : Σ = 1/(1+T_Φ) ∈ (0,1]. Lemmes Φ1-Φ4 : Φ1) T_Φ ≥ 0, Φ2) Σ ∈ (0,1], Φ3) ajout arête négative ⇒ T_Φ↑ ⇒ Σ↓, Φ4) suppression contradiction ⇒ T_Φ↓ ⇒ Σ↑.
- **signature_lean** :
```
-- structure PhiGraph where
--   nodes : Finset V
--   edges : List (V × V × Float)
-- def tension (phi : PhiGraph) : Float :=
--   phi.edges.foldl (fun acc (_, _, w) => acc + max 0 (-w)) 0
-- def sigma_from_phi (phi : PhiGraph) : Float := 1 / (1 + tension phi)
-- theorem phi2_sigma_bounded (phi : PhiGraph) : 0 < sigma_from_phi phi ∧ sigma_from_phi phi ≤ 1
```
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Chantier_M2_Phi_t;Dynamique_Sigma;Espace_Etat_Obsidia
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : MATH_RESEARCH;OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : définition formelle du type V (nœuds) | type τ pour les relations | convention sur w (continu ou discret ?)
- **source_declaree** : algo protocole ect math formalisation obsidure .txt — lignes 27279-28500
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : NON_FOURNI_PAR_SOURCE
- **implementation_lean** : OUI
- **consommateurs_declares** : OBSIDURE;MATH_RESEARCH;OBSIDURE
- **niveau_preuve** : SIGNATURE_LEAN_CANDIDATE_NON_COMPILEE
- **utilisable_preuve** : False
- **notes** : CANONICAL_CANDIDATE. M2 FULL = version complète de la structure Φ. Les 4 lemmes Φ1-Φ4 forment la base pour prouver la monotonie Σ. Lean-candidats prioritaires : phi2_sigma_bounded (Φ2) et sigma_from_phi monotone décroissante en T_Φ.
