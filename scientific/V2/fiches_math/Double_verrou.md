# Double_verrou — Double-verrou — Vérification Simultanée Math + Énergétique

- **type** : protocol
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- Double-verrou : Concept → Bool
-- double_verrou(C) = verrou_math(C) ∧ verrou_energetique(C)
-- verrou_math(C) : cohérence structurelle formelle (ex: Σ(t) ≥ 0.9)
-- verrou_energetique(C) : énergie stable (ex: E_utile > seuil ∧ |Γ| < ε)
-- C accepté comme Σ★ ssi double_verrou(C) = True
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Double-verrou = vérification simultanée sur deux axes : (1) axe mathématique — cohérence structurelle formelle, (2) axe énergétique — stabilité vibratoire / thermodynamique. Un concept ne peut être accepté comme Σ★ que s'il passe les deux verrous simultanément. Formule implicite : 'double verrou (structure mathématique cohérente + énergie stable)'. Usage dans le pipeline : après AVDR et PF∞, avant d'émettre Σ★.
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Sigma_t;LERU;Sigma_star;ROM
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : OBSIDURE;COSMOS_THERMO;MATH_RESEARCH
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : seuils numériques précis pour verrou_math | seuils numériques précis pour verrou_energetique | lien avec E_utile de LERU | lien avec Σ(t) ∈ [0,1]
- **source_declaree** : algo protocole ect math formalisation obsidure .txt (2026-06-25) — lignes 7262, 7566, 7596, 7583
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : NON_FOURNI_PAR_SOURCE
- **implementation_lean** : NON
- **consommateurs_declares** : OBSIDURE;OBSIDURE;COSMOS_THERMO;MATH_RESEARCH
- **niveau_preuve** : SYMBOLIQUE_SANS_PREUVE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. Double-verrou = garde-fou final avant d'accepter une vérité dans Obsidia. Analogie dans le kernel X-108 : L(x)=0 ∧ ticket vérifié = double condition de PoG. Usage : tout concept ajouté à Σ★ doit passer ce double test.
