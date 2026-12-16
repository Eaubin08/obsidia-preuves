# Dette_Cognitive_Dc — Dette Cognitive Dc — Accumulation par Décisions Rapides

- **type** : law
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- Dc : S → ℝ≥0
-- L(s) = f(Dc(s), V(s), C(s))
-- dDc/dt > 0 si décision rapide / non gouvernée
-- dDc/dt < 0 si HOLD respecté + résolution active
-- Dc ↑ ⟹ L ↑ ⟹ instabilité ↑
-- Dc = 0 ⟹ système sans dette (état idéal)
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Dette cognitive Dc : S→ℝ≥0 mesure la dette accumulée par des décisions rapides ou non gouvernées. L(s) = f(Dc(s), V(s), C(s)) — la fonction de Lyapunov dépend de la dette cognitive, de la volatilité et de la cohérence. Dc augmente quand le système prend des décisions sans respecter τ ou sans vérifier les invariants. Dc↑ ⇒ L↑ ⇒ instabilité↑. Réduction : Dc décroît quand HOLD est respecté et que les contradictions sont résolues.
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Valeur_Cognitive_Vc;Lyapunov_Complet_5termes;Dynamique_Sigma
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : OBSIDURE;MATH_RESEARCH
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : forme concrète de f(Dc, V, C) | mesure opérationnelle de Dc
- **source_declaree** : algo protocole ect math formalisation obsidure .txt — lignes 38014-38600
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : NON_FOURNI_PAR_SOURCE
- **implementation_lean** : NON
- **consommateurs_declares** : AUCUN;OBSIDURE;MATH_RESEARCH
- **niveau_preuve** : SYMBOLIQUE_SANS_PREUVE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. Dette cognitive = analogue de la dette technique mais pour la gouvernance décisionnelle. Lien fort avec Lyapunov : Dc est un composant implicite de L.
