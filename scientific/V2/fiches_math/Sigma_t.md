# Sigma_t — Σ(t) — Cohérence interne du moteur

- **type** : metrics_triple
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- Σ : Time → [0,1]
-- Σ(t) < ε → INCOHERENCE_STATE
-- Σ(t) ∈ [0.8, 0.9] → ALERTE
-- Σ(t) < 0.8 → ARRET_IMMEDIAT
-- seuil opérationnel cible : Σ(t) ≥ 0.9
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Σ(t) ∈ [0,1] — cohérence interne (mémoire, lois, décisions). Seuil critique ε : si Σ(t) < ε → incohérence (contradictions logiques, hallucinations). Seuils opérationnels : Σ(t) ∈ [0.8,0.9] = alerte jaune. Σ(t) < 0.8 = arrêt immédiat (P39). Cible : Σ(t) ∈ [0.9, 1]. Une décision violant une loi obsidienne → Σ(t) chute. Σ(t) est mesurée en continu dans le moteur.
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Sigma_t;lambda_t
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : OBSIDURE;KERNEL_X108
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : fonction de calcul de Σ(t) à partir des états | définition formelle du seuil ε | lien avec les métriques S, L du kernel X108
- **source_declaree** : algo protocole ect math formalisation obsidure .txt (2026-06-25) — lignes 3294, 3307-3311, 3335, 4177-4178
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : NON_FOURNI_PAR_SOURCE
- **implementation_lean** : NON
- **consommateurs_declares** : OBSIDURE;OBSIDURE;KERNEL_X108
- **niveau_preuve** : SYMBOLIQUE_SANS_PREUVE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. Σ(t) est LA métrique centrale de cohérence du moteur Obsidia. Parallèle avec la Lyapunov function du kernel (L(x) ≤ 0.05 = stable). À ne pas confondre avec S dans les métriques kernel scellées. Σ(t) appartient au framework Obsidure, pas au kernel X108 scellé.
