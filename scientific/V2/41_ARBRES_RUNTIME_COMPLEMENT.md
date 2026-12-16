# 41 — Complément runtime des 34 arbres (lecture statique des 6 modules consommateurs)
Source : Desktop\obsidia-brody-LLm--nouveau-genre-convergence-\brody\cognition\trees\ (534 lignes). Preuve = lecture de code, aucune exécution.

## Constats
- Vecteur : R^34 (N_TREES), composantes bornées par clamp [0,1] ; padding/troncature par build_activation_vector ; uniform_activation(0.1) par défaut. can_decide=False, can_emit_act=False, context_signal_only=True.
- Seuil : DEFAULT_THETA=0.15 réellement utilisé (dominant_trees, défaut θ de shazam_cognitif, tree_signal_packet). Règle : dominant ⇔ a_i >= θ (non strict). Dominant ≠ autorité.
- Pas de fonction d'activation native (sigmoïde/softmax) ni matrice ni propagation inter-arbres dans ces 6 modules : seulement clamp + seuil + test d'inclusion d'ensembles. INTER_TREE_LINKS reste PROVISIONAL.
- Convention d'index : dominant_ids = dimensions 0-based ; tree_id = dim+1.
- Patterns (shazam_cognitif._PATTERN_MAP, triplets d'ids d'arbres, inclusion ⊆ dominants) : {2,3,4} LANGUAGE ; {5,6,15} CAUSAL_REASONING ; {7,8,29} RISK_CONFLICT ; {10,11,27} AUTHORITY_TRUST ; {13,14,15} EPISTEMIC_UNCERTAINTY ; {26,27,33} GOVERNANCE_SOVEREIGNTY. NB : comparés à dominant_ids (0-based) alors que les clés semblent 1-based → possible décalage d'un cran (à vérifier par exécution sur copie TEMP).
- memory_world_mapper : _MEMORY_DOMAINS={memory,context,epistemics}, _WORLD_DOMAINS={governance,ethics,planning,social} en minuscules ; le registre emploie des domaines en MAJUSCULES (EPISTEMICS, GOVERNANCE, PLANNING, SOCIAL…) → correspondance exacte jamais vraie par lecture statique, memory_relevance/world_relevance probablement toujours 0. HYPOTHÈSE à confirmer par exécution sur copie TEMP.
- Provenance compilée utilisée par find_dominant_trees : champs source_row_id, source_pack, source_provenance, source_reference, compilation_status, authority, readonly, emits_act, can_decide, memory_write, graphiti_write, neo4j_write, uniquement si tree.compilation_status n'est pas None (16/34 : arbres 4–8, 12–18, 22, 29, 32, 34). Les 18 autres : provenance compilée absente ≠ fonctionnalité absente.

## 9 domaines runtime → arbres
I_FONDAMENTAUX 1–5 · COGNITION 6–10 · EPISTEMICS 11–15 · SOCIAL 16–19 · PLANNING 20–22 · TEMPORAL 23–25 · GOVERNANCE 26–29 · META 30 · INFRASTRUCTURE 31–34.
Correspondance 8 familles canoniques ↔ 9 domaines : NON ÉTABLIE par source (aucun mapping natif trouvé dans ces modules) ; ne pas inventer.

## Limites
Modules lus par grep ciblé et extraits, pas intégralité ligne à ligne de tree_registry/tree_signal_packet. Producteurs hors module (periph. periphery_ops) non tracés.
