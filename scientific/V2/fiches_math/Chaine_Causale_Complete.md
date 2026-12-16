# Chaine_Causale_Complete — Chaîne Causale Complète Obsidia — Φ ⇒ … ⇒ A*(t)

- **type** : protocol
- **status_index** : CANONICAL_CANDIDATE
- **groupe** : CANDIDAT_CANONIQUE_NON_DEMONTRE
- **expression_formelle_index** :
```
-- Φ(t) = (V,E,τ,w) → T_Φ = Σmax(0,-w(e))
-- T_Φ → Σ = 1/(1+T_Φ)
-- Σ → Ṁ = a(1-Σ) + bλ + c‖U‖
-- Ṁ → Coût(A,t) = κ(A)·(1+Ṁ)·q(U)/Rc
-- Coût → Θ = m(x,t)/(k·q(U))
-- Θ → A_adm(t) = {A : Coût(A,t) ≤ Θ}
-- A_adm → A*(t) = argmax_{A∈A_adm} J(A,t)
-- A*(t) → s_{n+1} = Φ(s_n) [dérive ou stabilité]
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Chaîne causale complète reliant tous les modules Obsidia : Φ(t) [graphe de sens] ⇒ T_Φ [tension structurelle] ⇒ Σ [cohérence] ⇒ Ṁ [dynamique d'état] ⇒ Coût(A,t) [coût P161] ⇒ Θ(t,x) [seuil admissible] ⇒ A_adm(t) [ensemble admissible] ⇒ A*(t) [action optimale] ⇒ dérive ou stabilité. Chaque flèche est une loi formalisée ou à formaliser. La chaîne est la colonne vertébrale du moteur Obsidure.
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Phi_t_Structure_Formelle;M1_Sigma_Proprietes_Formelles;Cout_Canonique_P161;Marge_Securite_m;Fonction_Objectif_J
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : MATH_RESEARCH;OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : formalisation de chaque flèche comme lemme/théorème | composition formelle des modules (ordre fixe ?)
- **source_declaree** : algo protocole ect math formalisation obsidure .txt — lignes 35200-35865
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : P161
- **implementation_lean** : NON
- **consommateurs_declares** : OBSIDURE;MATH_RESEARCH;OBSIDURE
- **niveau_preuve** : SYMBOLIQUE_SANS_PREUVE
- **utilisable_preuve** : False
- **notes** : CANONICAL_CANDIDATE. La chaîne causale est la vue architecturale complète d'Obsidure. Chaque ⇒ correspond à une loi déjà indexée (M1→M4). Permet de voir que toute dégradation sémantique (Φ) se propage jusqu'à la décision A*(t). Colonne vertébrale du moteur.
