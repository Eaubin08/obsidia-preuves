# Attestations d'intégrité du moteur Obsidia

Le moteur et ses preuves complètes sont conservés dans des dépôts privés, **non ouverts à la démonstration, y compris en revue privée**. Ce dossier publie seulement des **engagements vérifiables** : des empreintes et un horodatage. Aucun code, aucun fichier de preuve et aucun secret n'est publié ici.

## Contenu
| Fichier | Rôle |
|---|---|
| `SHA256SUMS_PIECES_MOTEUR.txt` | Empreintes SHA256 de sept pièces (journal d'exécution v1.3.0, invariants, rapport moteur, rapport Proofkit, manifeste Lean, deux fichiers Lean), avec le commit des dépôts au moment du relevé (18 décembre 2026). |
| `ancre_v1.1.0/` | Horodatage RFC 3161 (FreeTSA) de la racine de Merkle du moteur v1.1.0 : jeton `.tsr`, métadonnées `.json`, certificat public du service d'horodatage. |

## Ce que ces pièces établissent
- **Les empreintes** engagent le contenu exact des pièces au 18 décembre 2026 : si une pièce est un jour divulguée, quiconque pourra vérifier qu'elle est identique à celle relevée.
- **L'ancre RFC 3161** établit que la racine de Merkle du moteur v1.1.0 (600 fichiers) existait au plus tard le **11 mars 2026 à 19:24:45 GMT**, selon un service d'horodatage tiers.

## Ce qu'elles n'établissent pas
- Elles ne prouvent pas la qualité des résultats, ni une certification du runtime actuel.
- Les empreintes de ce dossier datent du 18 décembre 2026 ; seule l'ancre RFC 3161 atteste d'une date antérieure.

## Vérifier l'ancre (OpenSSL)
La racine de Merkle (hexadécimal) est dans `rfc3161_anchor_v110.json`. L'empreinte horodatée est le SHA256 des octets de cette racine :
`4d88239781425e6e3468ed7fbc41b077d3719104d6532e98567548a47cd33719`

```
openssl ts -verify -digest 4d88239781425e6e3468ed7fbc41b077d3719104d6532e98567548a47cd33719 -sha256 \
  -in rfc3161_anchor_v110.tsr -CAfile cacert.pem -untrusted freetsa_tsa.crt
```
Résultat attendu : `Verification: OK`. `cacert.pem` est le certificat racine publié par FreeTSA (https://freetsa.org/files/cacert.pem).

## Vérifier un fichier, s'il est un jour divulgué
```
certutil -hashfile NOM_DU_FICHIER SHA256        (Windows)
sha256sum NOM_DU_FICHIER                          (Linux, macOS)
```
Comparer avec la ligne correspondante de `SHA256SUMS_PIECES_MOTEUR.txt`.
