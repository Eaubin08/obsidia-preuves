# CreativeKernel — CreativeKernel — Module de Bruit Contrôlé

- **type** : algorithm
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- CreativeKernel : bruit_contrôlé → créativité
-- Jitter(h) = h + N(0, σ_jitter) sur les états cachés h
-- Dropout_attention : ∀ tête t, P(désactiver t) = p_dropout
-- Span_mask : remasquer k tokens dans la séquence déjà produite
-- Cache_jitter : KV(t) = KV(t) + N(0, σ_cache)
-- Slider : s ∈ [0,1] → σ_jitter = f(s), p_dropout = g(s), σ_cache = h(s)
-- Cohérence : Balance_fractale filtre le bruit excess
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Implémentation pratique de la Calibration_Chaotique_Symbiotique. Module qui injecte un bruit modulable via quatre méthodes : (1) Jitter : perturbations légères des représentations cachées, (2) Dropout d'attention : désactivation sélective de têtes d'attention, (3) Span-mask : remasquage de tokens déjà produits pour forcer la recomposition, (4) Cache-jitter : bruit gaussien faible sur les états clé-valeur. Un slider unique règle le degré d'exploration créative tout en maintenant la cohérence via la balance fractale.
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Calibration_Chaotique_Symbiotique;PatchMixer;Critic_Trio;Balance_Exponentielle
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : OBSIDURE
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : valeurs de σ_jitter, p_dropout, σ_cache par domaine | fonction f(s), g(s), h(s) du slider | critère de cohérence de la balance fractale post-bruit
- **source_declaree** : algo protocole ect math formalisation obsidure .txt (2026-06-25) — lignes 19054-19060
- **source_resolue** : NON
- **source_locale** : NON_FOURNI_PAR_SOURCE
- **source_sha256** : NON_FOURNI_PAR_SOURCE
- **index_sha256** : 1e03d58122962cfc969fe26d514aa6b6ecf5abb48b0e2f9b8c176933783bc937
- **index_generated_at** : 2026-06-25
- **index_source_root** : C:\Users\User\Desktop\formalisation_math
- **relations** : Calibration_Chaotique_Symbiotique;Critic_Trio;PatchMixer
- **implementation_lean** : NON
- **consommateurs_declares** : OBSIDURE;OBSIDURE
- **niveau_preuve** : SYMBOLIQUE_SANS_PREUVE
- **utilisable_preuve** : False
- **notes** : PROVISIONAL. CreativeKernel est le module d'injection de bruit créatif. Travaille en pipeline avec PatchMixer (recombinaison) et Critic_Trio (évaluation). Le slider permet de contrôler le niveau d'exploration : bas = exploitation, haut = exploration. Distinct de la balance exponentielle qui équilibre, pas qui perturbe.
