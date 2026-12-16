# X110/X111 — Chaîne d'apprentissage, réconciliation E4/C6, matrice de qualification
Sources lues (lecture seule, donneur F10) : `x110-autonomous-repair-proof-isolated/{p1_p2_p3_p4_native_chain_and_e4.py, x110_runner.py, independent_oracle/*}`, `x111-.../{x111_runner.py, independent_oracle/*}`. Aucune exécution moteur à ce stade (rejeu sur copie TEMP = contrôle ouvert).
Invariants : FREEZE=HOLD · RELEASE=HOLD · KX108_AUTHORITY=UNCHANGED · CANONICAL_PROMOTION=FALSE · NO_PUSH. Verdict : NON PARTAGEABLE EN L'ÉTAT.

## 1. Chaîne reconstruite (étape → producteur → consommateur → statut)
| Étape | Producteur (source native) | Consommateur | Statut |
|---|---|---|---|
| OBSERVATION | `eval_batch_in_profiles` (X100_SYNTHESIS_ENGINE) sur profils copiés | oracle | exécuté (historique) |
| ERREUR | verdict PARTIAL (`missing_main_predicate_after_relative`) | diagnostic | observé |
| DIAGNOSTIC | `p1_p2_p3_diagnose_and_audit`, `score_probe` (6 sondes) | hypothèses H1/H2 | codé |
| MÉTHODE | hypothèses natives H1 (réutil. X109), H2 (rel_member seul) | sandbox | **REJETÉES** → HOLD_NEW_PRIMITIVE_REQUIRED |
| GÉNÉALOGIE | `X110_METHOD_PROVENANCE.csv` (6 lignes **écrites en dur**) + ledger | lecteur humain | déclaratif, non calculé |
| RÉUTILISATION | ops X106 `NATIVE_REUSED` (`apply_x106_op`) | C1/C4 | exécuté |
| ADAPTATION | `patch_h2_guard_repetition_after_relative_verb` (X109) | C1/C5 | exécuté |
| PRIMITIVE | `patch_e4_right_branching_chained_rel` = RIGHT_BRANCHING_OBJECT_RELATIVE_CHAIN_BINDER, origine **TEACHER_SUPPLIED** | C6 | fournie |
| RECONSTRUCTION | patch AST de `french_grammar.py`, rechargé en nouveau process (DELAYED 150) | oracle | exécuté, reconstruit une méthode **enseignée** |
| EXÉCUTION / ORACLE | `eval_cfg` → `score_x110_case` (scorer scellé SHA dans X110_ORACLE_MANIFEST) | résumé | exécuté |
| VERDICT | `summarize` (PASS/PARTIAL/FAIL/HOLD, F1) | rapport | exécuté |
| SIGMA | `sigma_audit` : `PeripheralSignalPacket(can_emit_act=False)` + `assert_non_sovereign` → `DomainAggregate(META)` → `GuardX108().decide` | colonne sigma_gate | signal **non souverain**, 1 sonde, pas une certification |
| KX108 | `GuardX108` appelé en lecture ; aucune autorité émise | — | AUTHORITY=UNCHANGED |

## 2. Réconciliation E4 / C6 (pas de contradiction : objets différents)
- **E4_PROBE 5/6, SIGMA_GATE 0, FAILED** = test unitaire de 6 sondes, critère strict ; la sonde CHAIN-1 (homographe « lit ») reste PARTIAL ⇒ gate HOLD.
- **C6 450/450 + DELAYED 150/150** = examen de 600 cas (25 surfaces, 25 AST) avec la primitive E4 injectée. La forge (`i % 4` sur gabarits identiques, décalage `(i+1)%4`) a exclu « que le voisin lit » : la sonde en échec n'est pas dans l'examen.
- **Constat de provenance** : dans `main()`, les niveaux E0–E3 (`passed_probe`=4, `sigma_gate`=gate E0) sont **codés en dur** ; seul E4 est mesuré. « Enseignement E0–E4 » n'est donc pas une progression expérimentale mesurée.
- Définitions de configs (`x110_runner.eval_cfg`) : C0 aucune ; C1 ops natives + X109_H2 ; C2 placebo (no-op) ; C3 incompatible (hook inexistant) ; C4 ops natives sans patch FR (réutilisation) ; C5 toutes ops X106 (dont teacher) + X109_H2, sans E4 ; C6 = C5 + patch E4.
- Ce que le système savait (X106/X107/X109 acquis) / reçu (E4, TEACHER_SUPPLIED) / adapté (X109_H2) / produit (rien d'autonome : H1/H2 rejetées).
- Sigma ≠ certification ≠ KX108 : aucun des trois n'est franchi par C6.

## 3. Gains causaux X110 (sur 450 ; delayed 150)
C4−C0=+45 (réutilisation) · C1−C4=+108 (adaptation) · C6−C5=+72 (E4 enseignée) · delayed +75 (C0 75 → C6 150). Placebo=C0 et incompatible=C0 : témoins négatifs propres. Régressions X107 240/240, X109 120/120.
**Limite** : diversité réelle 25 surfaces / 25 AST / 13 graphes sur 600 cas (24 répétitions) ⇒ 450/450 n'est pas 450 observations indépendantes.

## 4. X111 (CERT 250, DELAYED 200, 21 familles, 600 surfaces, 368 AST, 44 graphes)
C0 170 · C1 212 · C4 178 · **C5 (synthèse autonome) 212 = C1** ⇒ gain autonome 0 → HOLD_CAPABILITY_GAP · C6 teacher 225 (18 PARTIAL, 7 FAIL) · delayed 146 → 182/200. Les 7 (6) FAIL sont identiques à C0 : non introduits par l'enseignement. FP=27, fausses attaches 0. Régressions X110 600/600, X107 240, X109 120.

## 5. Matrice de qualification de l'apprentissage
| Notion | Positif | Négatif/placebo/incompat. | Retardé | Indépendant | Verdict |
|---|---|---|---|---|---|
| REUSE | C4−C0=+45 | C2/C3=C0 | oui (nouveau process) | non (même parseur/oracle isolé) | ÉTABLI, partiellement indépendant |
| ADAPTATION | C1−C4=+108 ; X111 C1=212 | idem | oui | non | ÉTABLI (même pile) |
| COMPOSITION | C5 (ops X106+X109) | idem | — | non | NON ISOLÉE (pas de test dédié) |
| DERIVATION | H1/H2 natives | rejetées | — | — | ÉCHEC natif |
| RECONSTRUCTION | C6 delayed 150/150 ; X111 182/200 | idem | oui | non | ÉTABLI **après enseignement** |
| TRANSFER | X111 (autres familles) | 7 FAIL stables | oui | partiel (forge X111 distincte) | PARTIEL |
| GENERALIZATION | X111 C6 225/250 | FAIL=C0 | 182/200 | partiel | PARTIEL/HOLD |
| INVENTION | aucune | H1/H2 rejetées | — | — | NON ÉTABLIE |
| AUTONOMOUS_DISCOVERY | C5−C1=0 | — | — | — | NON ÉTABLIE (HOLD_CAPABILITY_GAP) |
Règle appliquée : reconstruction-après-enseignement **non promue** en invention.

## 6. Dépendances communes (indépendance limitée)
Même `french_grammar.py` patché ; même `X100_SYNTHESIS_ENGINE`; même superviseur x106; générateurs (`forge_x110/x111_exam.py`) et scorers dans le même isolat (scellés par SHA mais écrits par la même chaîne) ; scorers X110 et X111 de 49 lignes, quasi identiques ; timestamps forge 22:12:00 → chaîne 22:12:13 → scellé 22:12:14 → runner 22:14:12 (même session). Indépendance = niveau 2 sur 4 (séparation physique, pas d'auteur/moteur distinct).

## 7. Contrôles encore ouverts (non faits)
Rejeu X110/X111 sur copie TEMP ; test de la sonde « lit » dans un examen ; vérif. que E0–E3 mesurés ; qualification indépendante du scorer. Aucun n'est PASS.

## 8. Addendum de consolidation (rattachement aux lignes natives)
Registre : E0_E3_RESULTS=HARDCODED · E4_PROBE=5/6 · E4_SIGMA_GATE=HOLD · C6_ABLATION=450/450 · C6_DELAYED_RECONSTRUCTION=150/150 · X110_CASES=600 · SURFACES=25 · AST=25 · GRAPHES=13 · X111_H1=REJECTED · X111_H2=REJECTED (hypothèses H1/H2 de la chaîne native p1_p2_p3_p4 ; l'étiquette X111 de la consigne est reprise telle quelle) · X111_AUTONOMOUS_DISCOVERY=HOLD (C5−C1=0) · KX108_AUTHORITY=UNCHANGED.
Fichier `p1_p2_p3_p4_native_chain_and_e4.py` : `patch_h1_x109_only` l.48, `patch_h2_mark_rel_member_only` l.52, `patch_e4_right_branching_chained_rel` l.65, `sigma_audit` l.109, `eval_probe_sandbox` l.127, `score_probe` l.167, `main` l.186 ; E0 mesuré l.188–189 ; **valeurs codées en dur : l.222–225 (E0–E3 : `passed_probe: 4`, `total_probe: 6`, `sigma_gate: gate_e0` copié de E0, verdict littéral HOLD_NEW_PRIMITIVE_REQUIRED)** ; E4 l.226 seul calculé (`p_e4`, `gate_e4`) ; provenance en dur (liste `prov`) ; ledger E4 avec SHA d'une chaîne littérale (`sha256(b"…_V1")`, non un hash de code). Lignes 222–225 : E1–E3 sont donc des objets méthodologiques (niveaux d'assistance), pas des mesures ; E0 seul est mesuré (4/6 base), E1–E3 recopient E0 sans réévaluation.
`x110_runner.py` : `verify_x110_seal` l.36, `summarize` l.45, `eval_cfg` l.~71, `main` l.~100 (C0–C6 liste de tuples).
**Effet exact de `(i+1)%4`** : dans `forge_x110_exam.py`, l'index de gabarit cyclique `i%4` répète 25 gabarits ; le décalage de voisin `(i+1)%4` ne génère jamais le motif « que le voisin lit » (homographe de la sonde CHAIN-1). Donc la sonde en échec E4 (5/6) est hors du support de l'examen C6 : C6 450/450 ne peut ni confirmer ni infirmer ce cas. Différence de corpus : E4 = 6 sondes ; C6 = 600 cas / 25 surfaces.
**Circularité** — risque : forge, scorer, parseur patché et superviseur partagent l'isolat (même auteur/session). Dépendances communes : `french_grammar.py`, `X100_SYNTHESIS_ENGINE`, `x106`. Circularité **démontrée** : aucune par lecture ; seule la quasi-identité du scorer et la répétition des gabarits est démontrée (limite de diversité, pas fuite d'étiquettes). Non rejoué : cette analyse repose sur la lecture des sources, les moteurs n'ont pas été exécutés.
