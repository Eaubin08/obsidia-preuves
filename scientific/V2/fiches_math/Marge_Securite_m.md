# Marge_Securite_m — Marge de Sécurité m — Distance au Bord du Domaine

- **type** : algorithm
- **status_index** : CANONICAL_CANDIDATE
- **groupe** : CANDIDAT_CANONIQUE_NON_DEMONTRE
- **expression_formelle_index** :
```
-- m(x,t) := min_i(-Ci(x)) = min{-CE(x), -CR(x), -CΣ(x), -Cλ(x)}
--   -CE(x) = E(t) - E_min
--   -CR(x) = Rc(t) - Rc_min
--   -CΣ(x) = Σ(t) - Σ_min
--   -Cλ(x) = λ_max - λ(t)
-- Propriétés : m(x,t) > 0 ↔ x ∈ intérieur(D)
-- Région de bord : ∂D = {x ∈ D : m(x,t) ≤ m_crit}
-- Seuil P161 : Θ(t,x) = m(x,t) / (k · q(U(t)))
-- Lien coût→consommation : Δ(x,A,t) ≥ k·Coût(A,t)
-- Thm-F' : Coût(A,t) > m/k ⇒ Δ > m ⇒ m(U(x,A,t)) < 0 ⇒ x(t+) ∉ D
-- Python: def margin(state) = min(E-E_MIN, Rc-RC_MIN, Sigma-SIGMA_MIN, LAMBDA_MAX-lambda)
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Fonction de marge m(x,t) = min_i(-Ci(x)) qui mesure 'ce qu'il reste avant de violer le domaine'. m > 0 : strictement dans D. m = 0 : frontière (sens strict). La région de bord ∂D = {x ∈ D : m(x,t) ≤ m_crit} est le régime FORTE. Le seuil admissible P161 est construit via la marge : Θ(t,x) = m(x,t) / (k·q(U(t))). Avec ψ(c) = kc (linéaire), le lien coût-consommation devient : Δ(x,A,t) ≥ k·Coût(A,t). Forme V3 canonique : m(x,t) = min{-CE(x), -CR(x), -CΣ(x), -Cλ(x)}.
- **signature_lean** :
```
-- def margin (x : StateCore) : Float :=
--   min (min (x.E - E_MIN) (x.Rc - RC_MIN))
--       (min (x.sigma - SIGMA_MIN) (LAMBDA_MAX - x.lambda_))
-- def is_boundary (x : StateCore) : Bool := margin x ≤ M_CRIT
-- theorem margin_positive_iff_in_domain (x : StateCore) :
--   margin x > 0 ↔ in_domain x
```
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Chantier_M3_Domaine_Admissible;Chantier_M4_P161;Espace_Etat_Obsidia
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : MATH_RESEARCH;OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : valeurs numériques de E_min, Rc_min, Σ_min, λ_max, m_crit, k | choix de ψ définitive (linéaire kc est provisoire) | définition de la fonction de consommation Δ(x,A,t) (quelle forme?)
- **source_declaree** : algo protocole ect math formalisation obsidure .txt (2026-06-25) — lignes 24675-24716, 24748-24761, 25030-25113, 27212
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
- **notes** : CANONICAL_CANDIDATE. Marge_Securite = interface entre les contraintes de domaine et le seuil P161. Fonction de marge m = min des marges partielles sur E, Rc, Σ, λ. Implémentation Python fournie (fonction margin). Théorème clé (Thm-F'/V3) : dépassement de m/k ⇒ sortie de domaine — preuve directe via marge+consommation. Lean-candidat : margin_positive_iff_in_domain. Permet de dériver le seuil Θ sans l'axiomatiser.
