# Obsidia P1 — La gouvernance de l'action pour les organisations humaines et artificielles

> **Version candidate de publication V3.1 — PUBLICATION = HOLD · RELEASE = HOLD.** À valider par un humain avant tout dépôt.
> Ce dossier dit ce que P1 **est, démontre et ne démontre pas**. Il ne divulgue aucune implémentation propriétaire.

**Navigation :** [**Vision**](docs/01_VISION_P1.md) · [**Architecture**](docs/02_ARCHITECTURE_CONCEPTUELLE.md) · [**Résultats**](docs/05_RAPPORT_DES_QUALIFICATIONS.md) · [**Démonstration**](examples/README.md) · [**Limites**](docs/06_LIMITES_SCIENTIFIQUES.md) · [**Revue indépendante**](docs/09_CONDITIONS_DE_REVUE.md)

![Architecture constitutionnelle globale de P1](diagrams/01_architecture_constitutionnelle.svg)

## 1 · Vision
Les agents d'IA, les logiciels et les humains pressés savent de plus en plus **proposer** et **agir**. Mais *savoir faire n'est pas avoir le droit de faire*. P1 place entre une intention et son effet une **gouvernance explicite** : qui peut décider, de quoi, dans quel contexte, dans quelle limite — et que se passe-t-il quand ce droit manque. Le doute produit un **arrêt local et traçable (HOLD)**, jamais une action par défaut. P1 ne remplace pas les agents, logiciels et outils d'une organisation : il les **gouverne**.
→ [La vision en onze étapes](docs/01_VISION_P1.md)

## 2 · Architecture
Une **constitution** borne toutes les autorités. Le noyau **KX108** décide de l'admissibilité de l'exécution (ALLOW, HOLD, BLOCK). **Sigma**, **Brody** et **Obsidure** mesurent, analysent et proposent sans être souverains. Les exécuteurs n'agissent qu'après un ALLOW, puis un contrôle **POST** et, si l'autorité l'établit, une restauration.
→ [Architecture conceptuelle](docs/02_ARCHITECTURE_CONCEPTUELLE.md) · [Séparation des pouvoirs](diagrams/02_separation_des_pouvoirs.svg) · [Cycle PRE/ACT/POST](diagrams/03_cycle_pre_act_post_recuperation.svg) · [Récupération gouvernée](docs/10_RECUPERATION_GOUVERNEE.md)

## 3 · Résultats
| Résultat | Valeur | Nature |
|---|---|---|
| Qualifications expérimentales en laboratoire | **472/472 PASS** (223 + 187 + 62) | Validation expérimentale, recomptée |
| Dispositions constitutionnelles | **105 fonctionnellement démontrées** selon S31 — sous réserve de [réconciliation documentaire](docs/11_RECONCILIATION_DOCUMENTAIRE.md) ; **0 preuve formelle** | Rapport historique, non rejoué |
| Régression native historique | **732 PASS**, **124 SKIP** natifs, **146 sous-tests** | Rapports historiques, non rejoués |
| Divergences d'un rejeu incomplet (69) | **68 PASS + 1 bloqué** ; résultat composite **731/732** | Rejeu isolé, répété |
| Réconciliations « P1 Produit et administration » | **37/37** | Diagnostic isolé |
| Démonstrateur pédagogique | **9 scénarios, 29 étapes** | Hors preuve |

**Lecture.** Les campagnes sont **distinctes administrativement**, mais leurs assertions et propriétés peuvent **se recouvrir** : on ne les additionne pas. Les 124 SKIP natifs ne sont **pas** des PASS. → [Rapport des qualifications](docs/05_RAPPORT_DES_QUALIFICATIONS.md) · [Rapport scientifique](docs/04_RAPPORT_SCIENTIFIQUE.md) · [Maturité des capacités](docs/03_MATURITE_DES_CAPACITES.md)

![Niveaux de preuve](diagrams/07_niveaux_de_preuve.svg)

## 4 · Démonstration
Un **simulateur pédagogique synthétique**, sans dépendance, illustre les principes (autorisation contextuelle, refus hors mandat, séparation des fonctions, délégation et révocation, refus d'auto-autorisation, HOLD local, anti-rejeu, PRE/POST, récupération simplifiée).

```
cd examples
python p1_public_demo.py --check
```
**Ce n'est pas KX108** : aucune autorité cryptographique, aucune preuve native, journal en mémoire, scénarios prédéfinis. → [examples/README.md](examples/README.md)

## 5 · Limites
Pas de preuve formelle · équivalence stricte des 124 parcours conditionnels non démontrée · attestation indépendante opérationnelle non qualifiée · un test bloqué par un secret opérationnel · aucun parcours client de bout en bout · autorisation de production en HOLD.
→ [Limites scientifiques](docs/06_LIMITES_SCIENTIFIQUES.md) · [Trajectoire](docs/07_TRAJECTOIRE.md)

## 6 · Accès à la revue indépendante
Un relecteur peut **vérifier** les résultats par un rejeu contrôlé, sous charte, **sans redistribution du moteur**, et conserve la liberté de **rapporter des résultats négatifs et des réserves scientifiques**.
→ [Conditions de revue](docs/09_CONDITIONS_DE_REVUE.md) · [Protection et niveaux de diffusion](docs/08_PROTECTION_ET_DIFFUSION.md) · [Licence](legal/LICENSE_DRAFT.md)

---

## Où en est le produit
**8** capacités sont construites et qualifiées en laboratoire, **12** sont construites avec une qualification partielle, **3** sont envisagées et **4** ne sont pas établies — **dans P1** (la matrice décrit exclusivement P1). L'accès client effectif concerne 1 fonctionnalité sur 15 ; aucun parcours client de bout en bout n'est encore démontré (état du 14/12/2026). → [Matrice de maturité](docs/03_MATURITE_DES_CAPACITES.md)

## Livre blanc et parties sensibles
Le livre blanc P1 (édition V0.3) et les éléments de revue détaillés sont communiqués **sur demande**, après signature d'une [charte de confidentialité](legal/CHARTE_CONFIDENTIALITE_DRAFT.md). Contact : aetienne08260@gmail.com

## Droits
Tous droits réservés : lecture et test seulement. Voir [la licence](legal/LICENSE_DRAFT.md).

## Par où lire selon votre profil
| Vous êtes | Lisez d'abord |
|---|---|
| **Dirigeant ou responsable institutionnel** | [Vision](docs/01_VISION_P1.md) → [Maturité](docs/03_MATURITE_DES_CAPACITES.md) → [Trajectoire](docs/07_TRAJECTOIRE.md) |
| **Ingénieur ou architecte** | [Architecture](docs/02_ARCHITECTURE_CONCEPTUELLE.md) → [Récupération gouvernée](docs/10_RECUPERATION_GOUVERNEE.md) → [Exemples](examples/README.md) |
| **Scientifique ou relecteur** | [Rapport scientifique](docs/04_RAPPORT_SCIENTIFIQUE.md) → [Qualifications](docs/05_RAPPORT_DES_QUALIFICATIONS.md) → [Réconciliation documentaire](docs/11_RECONCILIATION_DOCUMENTAIRE.md) → [Limites](docs/06_LIMITES_SCIENTIFIQUES.md) |
| **Juriste ou conformité** | [Protection et diffusion](docs/08_PROTECTION_ET_DIFFUSION.md) → [Licence](legal/LICENSE_DRAFT.md) |

## Quatre niveaux de diffusion
| Niveau | Contenu | Où |
|---|---|---|
| **PUBLIC** | Vision, architecture conceptuelle, propriétés, métriques, limites, illustrations | Ce dossier |
| **PRIVATE REVIEW** | Matrices, assertions, provenance, dépendances, procédures de rejeu | Sous charte, revue indépendante |
| **STRICTLY PROPRIETARY** | Moteur, mécanismes internes sensibles | Jamais redistribué |
| **NEVER DISCLOSED** | Clés privées, secrets, registres opérationnels | Jamais, y compris en revue |

## Contenu et citation
- [`docs/`](docs/) · [`diagrams/`](diagrams/) (9 schémas SVG) · [`data/`](data/) · [`examples/`](examples/) · [`legal/`](legal/) (**projet**, à valider juridiquement)
- [`CITATION.cff`](CITATION.cff) — métadonnées de citation (sans DOI, affiliation ni licence définitifs)
- `MANIFEST_SHA256.csv` — empreintes de tous les fichiers de ce dossier

*Ce dossier ne constitue ni une publication, ni une release, ni un engagement juridique.*
