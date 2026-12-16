# Espace_Etat_Obsidia — Espace d'État Obsidia — StateCore Canonique V4/V5

- **type** : structure
- **status_index** : CANONICAL_CANDIDATE
- **groupe** : CANDIDAT_CANONIQUE_NON_DEMONTRE
- **expression_formelle_index** :
```
-- V4/V5 : x(t) = (Σ(t), Φ(t), M(t), Ṁ(t), Rc(t), E(t), λ(t), χ(t), U(t))
-- U(t) = (s(t), u(t), c(t)) ∈ [0,1]³
--   s(t) : stress/charge perçue
--   u(t) : urgence
--   c(t) : clarté d'intention (haute clarté = pénalité réduite)
-- ‖U(t)‖ := s(t) + u(t) + (1-c(t))  (norme contexte)
-- q(U) := 1 + γ‖U‖  (facteur de prudence, γ>0, q∈[1,1+3γ])
-- StateCore Python:
--   class StateCore: Sigma, Phi, lambda_, E, Rc, U, margin, boundary
-- Domaine V3 : D = {x : CE(x)≤0, CR(x)≤0, CΣ(x)≤0, Cλ(x)≤0}
--   CE: E_min - E(t)
--   CR: Rc_min - Rc(t)
--   CΣ: Σ_min - Σ(t)
--   Cλ: λ(t) - λ_max
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Définition canonique de l'espace d'état x ∈ X d'Obsidia. Version V4/V5 (la plus complète). Un état x(t) contient 9 composantes : Σ(t) = cohérence, Φ(t) = structure de sens (graphe étiqueté), M(t) = état moteur, Ṁ(t) = dynamique d'état, Rc(t) = ressources/capacité, E(t) = énergie/budget, λ(t) = tension/charge, χ(t) = état protocolaire (binaire), U(t) = contexte utilisateur (vecteur s/u/c). StateCore Python: classe avec sigma, phi, lambda_, E, Rc, U, margin, boundary.
- **signature_lean** :
```
-- structure StateCore where
--   sigma : Float  -- cohérence ∈ [0,1]
--   phi   : PhiGraph
--   lambda_ : Float  -- tension/charge ∈ [0, λ_max]
--   E : Float  -- énergie/budget ≥ E_min
--   Rc : Float  -- capacité ≥ Rc_min
--   U : Float × Float × Float  -- (stress, urgence, clarté) ∈ [0,1]³
```
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Chantier_M3_Domaine_Admissible;Chantier_M1_Sigma_t;Chantier_M2_Phi_t;Chantier_M4_P161;Marge_Securite_m
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : MATH_RESEARCH;OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : définition formelle du type PhiGraph | valeurs numériques des paramètres (E_min, Rc_min, Σ_min, λ_max, γ) | types pour χ(t) (booléen, entier fini, ou autre ?)
- **source_declaree** : algo protocole ect math formalisation obsidure .txt (2026-06-25) — lignes 24001-24015, 25488-25518, 27206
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
- **notes** : CANONICAL_CANDIDATE. StateCore est l'espace d'état minimal complet d'Obsidia (V4/V5). Remplace la version V0 (8 composantes sans U(t)) par une version V4 avec 9 composantes incluant le contexte utilisateur. Implémentation Python fournie (StateCore class). Le domaine admissible D est défini par 4 contraintes sur E, Rc, Σ, λ. Lié à toutes les structures mathématiques du moteur : Σ (M1), Φ (M2), D (M3), P161 (M4).
