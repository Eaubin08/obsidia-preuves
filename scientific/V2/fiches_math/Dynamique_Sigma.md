# Dynamique_Sigma — Dynamique de Σ — Cohérence comme Énergie Auto-Régulée

- **type** : law
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- Σ̇(t) = -α·T(t) + β·R(t)
--   T(t) = tensions actives (contradictions dans Φ)
--   R(t) = mécanismes de résolution actifs
--   α, β > 0
-- Lien Φ→Σ : Σ = sigma_from_phi(Φ) = 1/(1+T)
--   T := Σ max(0, -w) pour w ∈ poids(Φ)  (somme des poids négatifs)
-- Tests (M1.6) :
--   T1 : ajouter contradiction → Σ↓
--   T2 : résoudre contradiction → Σ↑
--   T3 : modifier contenu sans contradiction → Σ invariante
--   T4 : Σ bas constant → coûts P161 augmentent
-- Théorème Σ→Coût : Σ₁ > Σ₂ ⇒ Coût(A,t;Σ₁) < Coût(A,t;Σ₂)
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Équation dynamique de la cohérence Σ : Σ̇(t) = -α·T(t) + β·R(t) où T = tensions (contradictions actives) et R = résolution (clarification, réduction, arbitrage). Sans résolution : Σ décroît naturellement. Résolution active : Σ remonte. Lien Φ→Σ : sigma_from_phi(Φ) = 1/(1+T) où T = somme des poids négatifs dans le graphe Φ. Corollaire (Théorème Σ→Coût) : Σ₁ > Σ₂ ⇒ Coût(A,t;Σ₁) < Coût(A,t;Σ₂) — une action identique est plus coûteuse quand la cohérence chute.
- **signature_lean** :
```
-- def sigma_from_phi (phi : PhiGraph) : Float :=
--   let T := phi.edges.foldl (fun acc e => acc + max 0 (-e.weight)) 0
--   1 / (1 + T)
-- theorem sigma_cost_monotone (sigma1 sigma2 : Float) (h : sigma1 > sigma2) :
--   cost A t sigma1 < cost A t sigma2
```
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Chantier_M1_Sigma_t;Chantier_M2_Phi_t;Chantier_M4_P161;AVDR;Espace_Etat_Obsidia
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : MATH_RESEARCH;OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : définition formelle de 'tension' T (comment la mesurer dans le graphe Φ ?) | définition de R (résolution) : quelles opérations constituent une résolution ? | valeurs des paramètres α, β (constants ou contextuels ?) | preuve que sigma_from_phi est bien dans [0,1]
- **source_declaree** : algo protocole ect math formalisation obsidure .txt (2026-06-25) — lignes 26398-26409, 26419-26440, 27210
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : P161
- **implementation_lean** : OUI
- **consommateurs_declares** : OBSIDURE;MATH_RESEARCH;OBSIDURE
- **niveau_preuve** : SIGNATURE_LEAN_CANDIDATE_NON_COMPILEE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. Dynamique_Sigma = équation différentielle de la cohérence. Pont Φ→Σ via sigma_from_phi : les contradictions dans le graphe sémantique Φ (poids négatifs) dégradent directement la cohérence Σ. Lien fort avec P161 : Σ↓ ⇒ ‖Ṁ‖↑ (L2) ⇒ Coût↑. Cette cascade Φ→Σ→Ṁ→Coût unifie les 4 chantiers M1-M4. Lean-candidat : sigma_from_phi ∈ [0,1] (borné) + sigma_cost_monotone.
