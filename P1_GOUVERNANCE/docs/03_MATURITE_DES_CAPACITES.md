# Matrice publique de maturité des capacités (dans P1)

> Statut au 17/12/2026, d'après les documents de consolidation de P1. **Aucune** capacité ne bénéficie d'une autorisation de production (HOLD).

**Périmètre.** Cette matrice décrit **exclusivement P1**. Un statut « envisagée » ou « non établie » signifie « non construit, non raccordé ou non démontré **dans P1, d'après les éléments examinés** » : il ne dit rien de l'existence d'un composant ailleurs dans Obsidia, qui n'a pas été évalué.

## Légende

| Statut dans P1 | Signification |
|---|---|
| **Construite et qualifiée (sandbox)** | Implémentée et vérifiée par des tests de laboratoire; pas de mise en service |
| **Construite, qualification partielle** | Implémentée, vérifiée en partie ou localement; écarts explicites |
| **Envisagée** | Cadrée, définie ou à raccorder; non construite ou non raccordée **dans P1** |
| **Non établie** | Aucune preuve ni documentation suffisante **dans les éléments P1 examinés** |

**Attention aux étiquettes.** « B1, B2A à B2H » désignent des **lots de qualification**, pas les segments B2B, B2C ou B2G.

## Synthèse

| Statut dans P1 | Nombre |
|---|---:|
| Construite et qualifiée (sandbox) | 8 |
| Construite, qualification partielle | 12 |
| Envisagée | 3 |
| Non établie | 4 |

## Détail

| # | Domaine | Capacité | Statut dans P1 | Accès client | Observé | Limite |
|---|---|---|---|---|---|---|
| C01 | Constitution | Constitution : 105 dispositions inventoriées | **Construite et qualifiée (sandbox)** | Sans objet | 105/105 dispositions fonctionnellement démontrées (rapport S31, 12/12/2026) sur données synthétiques | 0 preuve formelle; texte non ratifié; démonstration fonctionnelle seulement |
| C02 | Constitution | Séparation des pouvoirs (article 33) | **Construite et qualifiée (sandbox)** | Sans objet | Statut FUNCTIONALLY_DEMONSTRATED; qualification synthétique de laboratoire; blocage entre familles de droits | L'activation exige ratification et preuves reconnues |
| C03 | Constitution | Universalité des relations d'autorité (article 53) : classification des 15 familles d'acteurs | **Construite, qualification partielle** | Sans objet | Statut courant FUNCTIONALLY_DEMONSTRATED (S24 le 11/12/2026, repris à S29 le 12/12/2026) pour la classification complète des 15 familles, comme étiquettes descriptives. La table initiale R08 du même fichier conserve CONNECTED_NOT_DEMONSTRATED (statut historique, non mis à jour) | La relation d'autorité universelle n'est pas exercée en totalité (S23 : PARTIAL); aucune autorité ne découle d'une étiquette. Incohérence documentaire résiduelle déclarée (document 11) |
| C04 | Noyau | KX108 : décision PRE (ALLOW, HOLD, BLOCK) | **Construite et qualifiée (sandbox)** | Aucun | Refus d'un PRE falsifié, HOLD d'un PRE authentique, refus avant le noyau en sandbox | BLOCK authentique non établi; ALLOW authentique exige une attestation indépendante |
| C05 | Noyau | Séparation PRE / ACT / POST / récupération | **Construite et qualifiée (sandbox)** | Aucun | S35-A 223/223 et campagnes B 187/187, 62/62 en sandbox; restauration sous POST négatif authentifié | Qualification physique Windows, concurrence et reprise sous PRE authentique non démontrées. La restauration dépend de l'autorité et de l'état transactionnel (document 10) |
| C06 | Périphérie | Sigma : mesures et avis consultatifs | **Construite et qualifiée (sandbox)** | CLI locale | Avis tooling_build candidat; aucun verdict ne donne autorisation | Pas d'adaptateur générique vers les domaines clients arbitraires |
| C07 | Périphérie | Attestation indépendante opérationnelle (C132) | **Non établie** | Aucun | Aucune attestation indépendante opérationnelle n'est établie dans les preuves P1 examinées | Condition préalable à tout ALLOW authentique |
| C08 | Identités | Identités, fonctions, casquettes et mandats (candidats) | **Construite, qualification partielle** | CLI administrative locale | Mandats, expiration, révocation et refus testés en laboratoire; non souverains | Identités non authentifiées; mandat parent et émetteurs à reconnaître |
| C09 | Identités | Délégations bornées et révocation | **Construite, qualification partielle** | CLI administrative locale | Limites, expiration et révocation exercées dans des suites ciblées | Mission client bout en bout non démontrée |
| C10 | Identités | Juridictions et qualification contextuelle | **Construite, qualification partielle** | Aucun | Résolution candidate des droits effectifs; origine non reconnue produit HOLD | Reconnaissance des émetteurs et du registre non établie |
| C11 | Organisations | Administration d'organisations (modèle d'organisation, intake administratif) | **Construite, qualification partielle** | CLI locale | Intake organisationnel en lecture seule raccordé; suites ciblées passées | Pas de service multi-client; affectations non authentifiées |
| C12 | Organisations | Utilisateurs, fonctions, responsabilités, permissions | **Construite, qualification partielle** | CLI locale | Qualification contextuelle en laboratoire; aucune permission hôte modifiée | Source authentique de l'organisation non reliée |
| C13 | Agents | Gouvernance multi-agents (agents non souverains) | **Construite, qualification partielle** | Aucun workflow client | Rails PRE/POST, avis Sigma et propositions existent; refus et HOLD exercés en laboratoire | Workflow client complet non démontré; agents du client non raccordés |
| C14 | Agents | Obsidure : propositions de construction et de réparation | **Construite et qualifiée (sandbox)** | CLI développeur | Production candidate de propositions qualifiée historiquement | Aucune écriture sans approbation gouvernée; liaison intake vers proposition à construire |
| C15 | Cognition | Brody : revue sémantique de neutralité (article 11) | **Construite et qualifiée (sandbox)** | Aucun | Jalon S31 : corpus synthétique borné, sens ouverts conservés | Aucune vérité, absence universelle de biais ni qualification d'émetteur n'est inférée |
| C16 | Cognition | Raccordement de la mémoire fractale persistante à P1 | **Envisagée** | Aucun | Les documents P1 décrivent le composant (famille Brody/F10) comme un chantier distinct, dont le producteur est localisé hors de l'environnement P1. P1 définit seulement un contrat de consommation | Le module producteur est absent de l'environnement P1 : l'état de construction du composant hors P1 n'est pas évalué ici. Aucun substitut dans P1; raccordement non réalisé |
| C17 | Systémique | Couches OS0 à OS4 | **Construite, qualification partielle** | CLI technique | Chaque parcours conserve le contexte d'autorité ou s'arrête en HOLD; OS3 sans repli local si contexte non reconnu | OS3 de production non connecté à P1; la source canonique d'OS3 est une dépendance externe à P1, documentée et non évaluée ici |
| C18 | Produit | Niveau 1 : gouvernance universelle des infrastructures, logiciels, agents et processus | **Construite, qualification partielle** | 1/15 fonctionnalités avec accès client | Définitions 15/15; parcours client bout en bout 0/15 (14/12/2026) | Orchestration, API authentifiée, reprise client à construire |
| C19 | Produit | Niveau 2 : intelligence organisationnelle et optimisation métier | **Envisagée** | Aucun | Cadré pour la première sortie avec profondeur de démonstration progressive | Qualification sémantique non qualifiée |
| C20 | Produit | Niveau 3 : autonomie infrastructurelle progressive | **Envisagée** | Aucun | Construction initiale bornée envisagée | L'autonomie totale n'est pas un préalable de sortie |
| C21 | Externe | Traitement des remontées externes B2B et B2C (articles 55 quater et quinquies) | **Construite et qualifiée (sandbox)** | Sans objet | FUNCTIONALLY_DEMONSTRATED : signalement reçu en HOLD passif, qualification interne, aucune instruction implicite | Disposition constitutionnelle; ne vaut pas offre commerciale |
| C22 | Marché | Offres commerciales B2B, B2C et B2G | **Non établie** | Aucun | Aucune offre décrite dans les documents de consolidation P1 examinés | B2G : seule la famille constitutionnelle « institutionnelle » existe; ne pas confondre avec les campagnes de test B1 à B2H |
| C23 | Projets | Gouvernance de projets complexes et réunification massive | **Construite, qualification partielle** | Aucun | Pratique interne : 42 archives et reçus conservés avec SHA-256, 2 617 fichiers comparés, 1 358 artefacts inventoriés, réunification fonctionnelle 472/472 | Démontrée comme pratique de consolidation, non établie comme capacité produit |
| C24 | Formel | Modèle formel candidat d'une frontière de langage | **Construite, qualification partielle** | Aucun | Compilation stricte d'un binding candidat; vecteurs formels comparés aux sorties du moteur | Conformité du runtime et admission KX108 non établies |
| C25 | Produit | Traducteur et adaptateurs structurels (composant produit) | **Construite, qualification partielle** | CLI locale | Plusieurs familles d'adaptateurs qualifiées localement; hors périmètre de cette vitrine scientifique | Paires hors celles qualifiées non qualifiées; aucun accès client distant |
| C26 | Preuve | Anti-retour-arrière indépendant (anti-rollback) | **Non établie** | Aucun | Non démontré | Exige un témoin monotone indépendant ou un matériel qualifié |
| C27 | Autorité | Ratification constitutionnelle, validation juridique, autorisation de production | **Non établie** | Aucun | HOLD / PENDING | Actes humains et externes distincts de la qualification technique |

Sources documentaires par ligne : [`data/CAPABILITY_MATURITY_MATRIX.csv`](../data/CAPABILITY_MATURITY_MATRIX.csv).

## Évolution des dispositions constitutionnelles

![Évolution des dispositions](../diagrams/08_evolution_des_dispositions.svg)

Données : [`data/DISPOSITION_EVOLUTION.csv`](../data/DISPOSITION_EVOLUTION.csv). Réserves : [réconciliation documentaire](11_RECONCILIATION_DOCUMENTAIRE.md).
