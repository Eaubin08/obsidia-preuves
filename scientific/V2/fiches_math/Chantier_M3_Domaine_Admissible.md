# Chantier_M3_Domaine_Admissible — Chantier M3 — Domaine Admissible D(Σ,Φ,λ,χ,E) et Types de Dérives

- **type** : open_problem
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- Domaine admissible : D(Σ, Φ, λ, χ, E)
-- Contraintes minimales : Σ bornée, Φ structurée, λ ∈ [0,1], χ ∈ R, E ≥ 0
-- Conditions de sortie : {seuils, événements déclencheurs}
-- Dérive contrôlée : ∃ retour(t_retour) : état ∈ D à t_retour
-- Dérive instable : état ∉ D pendant Δt > seuil_instabilité
-- Dérive destructive : ∀ t > t_sortie, état ∉ D et ‖état‖ → ∞
-- Barrière obsidienne : B(état) ≥ 0 (B = 0 ↔ frontière domaine)
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Chantier mathématique ouvert PRIORITÉ ABSOLUE — équivalent du 'demi-plan critique dans Riemann'. Définir le Domaine admissible D(Σ, Φ, λ, χ, E) : ensemble des états où Obsidia peut exister légitimement. Sans domaine : tout est vrai → rien n'est prouvable. La dérive est un phénomène mathématique normal, pas un bug. Trois types de dérives : (1) Contrôlée — sort du domaine mais revient, (2) Instable — sort et ne revient pas immédiatement, (3) Destructive — sort et s'aggrave. Nécessité d'une fonction barrière obsidienne. Résultat attendu : 'on sait où Obsidia a le droit d'exister'.
- **signature_lean** :
```
-- def in_domain (s : State) (sigma phi lambda chi e : Float) : Bool
-- def drift_type (trajectory : List State) : DriftType  -- Controlled | Unstable | Destructive
-- def barrier (s : State) : Float  -- ≥ 0, = 0 à la frontière
```
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Chantier_M1_Sigma_t;Chantier_M2_Phi_t;P107;AVDR;Double_verrou
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : MATH_RESEARCH;OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : définition formelle des variables λ, χ (que représentent-elles dans Obsidia ?) | algorithme de classification des 3 types de dérives | forme explicite de la fonction barrière B | conditions suffisantes pour rester dans le domaine | relation domaine admissible ↔ Lyapunov gouvernance (L(x) des 57 preuves)
- **source_declaree** : algo protocole ect math formalisation obsidure .txt (2026-06-25) — lignes 22292-22310, 22406-22419, 22511-22525, 22620-22633
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : Double_verrou
- **implementation_lean** : OUI
- **consommateurs_declares** : AUCUN;MATH_RESEARCH;OBSIDURE
- **niveau_preuve** : SIGNATURE_LEAN_CANDIDATE_NON_COMPILEE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL — CHANTIER OUVERT PRIORITAIRE (résoudre en premier). M3 est le fondement : sans domaine défini, aucune preuve n'est possible sur M1, M2, M4. Point fort théorique déjà acquis : dérive = phénomène mathématique normal. Lean-candidat : 'condition de sortie ⇒ classification dérive'. Lien avec X-108 existant : le Double_verrou est une forme de barrière obsidienne (Lyapunov + filtre éthique).
