# AUDIT DE CONFIDENTIALITÉ — obsidia-preuves (HEAD 3d44240)

Lecture seule. Rien supprimé, aucune réécriture Git, aucun push. Verdict **séparé** du verdict scientifique.

## Périmètre
27 commits (`git log --all`), 1 branche `master`, 0 tag, 0 remote, 0 stash, reflog 27 entrées, `git fsck --lost-found` : aucun objet perdu. 447 objets accessibles, 284 blobs uniques scannés (7 binaires : 2 `.pyc`, 3 `.jsonl.gz`, 2 `.docx`). Fichiers supprimés dans l'historique : 6 `.gitkeep` seulement. Config locale : aucune valeur sensible.

## Résultats du scan (15 familles de motifs, historique complet)
| Famille | Occurrences | Constat |
|---|---|---|
| Secrets / tokens (github, sk-, AWS, clé privée, bearer, `secret=`) | 0 | Aucun |
| Adresse e-mail / téléphone | 0 | Aucun |
| Chemin Windows perso `C:\Users\…` | 29 (13 fichiers) | Placeholder « aucun chemin privé (C:\Users\...) » dans les README ; 1 chemin relatif de pytest (mineur) |
| Chemin Unix perso | 0 | — |
| URL http(s) | 3 | Documentation publique (pytest, schémas JSON) |
| Mojibake / BOM | 0 | — |

## Constats à traiter avant tout partage
1. **C1 — Correspondance privée.** `preuves/12-livre-blanc-p1/pieces/LETTRE_A_MICHEL_20261212.md` (93 lignes, première personne, commit `99708ea`). Le prénom « Michel » apparaît 13 fois dans 5 fichiers (lettre, `preuve.json`, index, guide). Pas d'adresse ni de téléphone. **Sensibilité : élevée.**
2. **C2 — `.pyc` suivis avec chemin absolu perso.** `preuves/02-f10-x88/generateur/__pycache__/corpus_x88.cpython-314.pyc` et `preuves/03-hard/generateur/__pycache__/corpus_hard.cpython-314.pyc` embarquent `C:\Users\<utilisateur masqué>\source\obsidia-preuves\…`. **Sensibilité : moyenne** (révèle le nom de session Windows). Pas de `.gitignore`.
3. **C3 — Nom de l'auteur.** Rapport BRODY (txt, ligne 13) et métadonnées `creator` du docx BRODY : nom complet du concepteur. Le docx P1 porte « Obsidia — document de travail » (neutre). **Sensibilité : faible à moyenne** (attribution voulue ou non à décider).
4. **C4 — Auteur Git** : `obsidia <local@localhost>` sur les 27 commits : neutre.
5. **C5 — Pas de LICENSE** : droits de réutilisation non définis.

## Éléments non trouvés (preuve d'absence limitée au contenu accessible)
Aucun secret, jeton, clé, e-mail, numéro, croquis privé (le dossier 13 est vide), composant propriétaire (moteur, `lexicon.db`, lots bruts) : absents du dépôt.

## Verdict de confidentialité
**NON PARTAGEABLE EN L'ÉTAT** (HOLD) : C1 et C2 bloquent. Aucun secret : le blocage vient de la correspondance privée et des chemins perso.

## Actions proposées (aucune exécutée ; décision <utilisateur>)
- Pour un partage : produire une **nouvelle copie propre** sans C1/C2 (ZIP filtré), ne pas modifier l'historique actuel.
- Si l'historique doit être diffusé : le réécrire serait une décision explicite d'<utilisateur> (hors mission).
- Décider de la mention du nom de l'auteur (C3) et de la licence (C5).

## Limites
Scan par motifs : un secret sous forme inhabituelle ou encodé pourrait échapper. Les `.docx`/`.pyc` ont été inspectés par texte et métadonnées, pas par analyse forensique complète.
