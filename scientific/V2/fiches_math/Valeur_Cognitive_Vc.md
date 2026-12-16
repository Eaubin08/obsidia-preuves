# Valeur_Cognitive_Vc — Valeur Cognitive Vc — CV = w₁·SFS + w₂·RI + w₃·RG

- **type** : law
- **status_index** : PROVISIONAL
- **groupe** : PROVISOIRE
- **expression_formelle_index** :
```
-- Vc : S → ℝ≥0
-- CV = w₁·SFS + w₂·RI + w₃·RG
-- SFS : Structural Fidelity Score ∈ [0,1]
-- RI : Refusal Integrity ∈ [0,1]
-- RG : Resolution Gain ∈ [0,1]
-- w₁, w₂, w₃ > 0, w₁+w₂+w₃ = 1
-- Propriété : Vc(Φ(s)) ≥ Vc(s)
-- Mint si CV > seuil_mint
```
- **expression_source_latex** : NON_FOURNI_PAR_SOURCE
- **definition** : Valeur cognitive Vc : S→ℝ≥0 mesure la valeur produite par un état s. Formule composite : CV = w₁·SFS + w₂·RI + w₃·RG. SFS = Structural Fidelity Score (fidélité structurelle), RI = Refusal Integrity (intégrité des refus — qualité des BLOCK/HOLD), RG = Resolution Gain (gain de résolution — amélioration apportée). Propriété : Vc(Φ(s)) ≥ Vc(s) — production de valeur croissante. Mint interne si CV > seuil. Preuve de Valeur Cognitive = analogue de Proof of Work mais pour la qualité décisionnelle.
- **signature_lean** : NON_FOURNI_PAR_SOURCE
- **code_source** : NON_FOURNI_PAR_SOURCE
- **variables** : Dette_Cognitive_Dc;Economie_Interne_Cognitive;Maturite_Cognitive_Metriques
- **hypotheses** : NON_FOURNI_PAR_SOURCE
- **contraintes** : NON_FOURNI_PAR_SOURCE
- **domaine** : OBSIDURE;MATH_RESEARCH
- **statut_source** : NON_FOURNI_PAR_SOURCE
- **bloc_principal** : NON_FOURNI_PAR_SOURCE
- **dependances_manquantes** : définition formelle de SFS, RI, RG | valeurs w₁, w₂, w₃ | seuil_mint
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
- **notes** : PROVISIONAL. Vc = valeur produite par le système. Croissante sous Φ (contraposée à L décroissante). Proof of Cognitive Value = alternative à Proof of Work pour valider la qualité gouvernementale.
