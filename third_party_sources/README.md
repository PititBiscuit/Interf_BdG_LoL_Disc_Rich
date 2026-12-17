# Sources des composants tiers



Ce dossier contient les archives de code source de composants tiers utilisés dans Interface BdG LoL – Discord Rich Presence.



## Pystray



- Version : 0.19.5

- Licence : LGPL-3.0-or-later

- Copyright : (C) 2016-2022 Moses Palmér

- Dépôt officiel : https://github.com/moses-palmer/pystray

- Tag : v0.19.5

- Commit : `1907f8681d6d421517c63d94f425f9cdd74d0034`

- Archive : `pystray-0.19.5.tar.gz`

- Taille : 48 172 octets

- Date de récupération : 17/12/2026



### URL de récupération



https://github.com/moses-palmer/pystray/archive/1907f8681d6d421517c63d94f425f9cdd74d0034.tar.gz



### Empreinte SHA-256



`2DF980E432F349815C8B1E88F910C085C161A17CE7294F73A0E8D7651C5D9BAC`



### Vérification des sources



Les 13 fichiers Python de l'archive source ont été comparés individuellement aux fichiers de Pystray 0.19.5 installés dans l'environnement de compilation.



- Fichiers comparés : 13

- Fichiers identiques : 13

- Fichiers différents : 0

- Fichiers manquants : 0



Les textes originaux des licences GPL et LGPL sont conservés dans l'archive ainsi que dans le dossier `licenses/pystray/` du projet.



Cette archive est conservée dans le cadre des obligations de redistribution de la LGPL v3.

---

## Certifi

- Version : 2026.11.20
- Licence : MPL-2.0
- Dépôt officiel : https://github.com/certifi/python-certifi
- Distribution : https://pypi.org/project/certifi/2026.11.20/
- Archive : `certifi-2026.11.20.tar.gz`
- Taille : 128 901 octets
- Date de récupération : 17/12/2026

### Méthode de récupération

Archive source téléchargée depuis PyPI avec la commande :

```powershell
python -m pip download --no-deps --no-binary=:all: --dest ".\third_party_sources" "certifi==2026.11.20"
```

### Empreinte SHA-256

`AF1CB240A8133F105AA52684A3A3258339D7F2FD0BD4E2812698FF5CF5588C4E`

### Vérification des sources

Les fichiers Python et le fichier de certificats de Certifi ont été comparés individuellement aux fichiers installés dans l'environnement virtuel de compilation.

- Fichiers comparés : 6
- Fichiers identiques : 6
- Fichiers différents : 0
- Fichiers manquants : 0

Le fichier `certifi/cacert.pem` a également été vérifié et correspond exactement à celui de l'archive source.

Les mentions légales originales et le texte intégral de la licence MPL 2.0 sont conservés dans le dossier `licenses/certifi/`.

Cette archive est conservée afin de permettre l'accès au code source correspondant dans le cadre des obligations de redistribution de la MPL 2.0.

---

## Sources supplémentaires des dépendances Python

Les archives suivantes correspondent aux versions des dépendances recensées dans le fichier `requirements-build.txt`.

| Composant | Version | Licence | Archive |
|---|---|---|---|
| pypresence | 4.6.2 | MIT | pypresence-4.6.2.tar.gz |
| psutil | 7.2.2 | BSD-3-Clause | psutil-7.2.2.tar.gz |
| Requests | 2.34.2 | Apache-2.0 | requests-2.34.2.tar.gz |
| python-dotenv | 1.2.4 | BSD-3-Clause | python_dotenv-1.2.4.tar.gz |
| Pillow | 13.0.0 | MIT-CMU et licences tierces | pillow-13.0.0.tar.gz |
| Six | 1.17.0 | MIT | six-1.17.0.tar.gz |
| urllib3 | 2.8.0 | MIT | urllib3-2.8.0.tar.gz |
| charset-normalizer | 3.5.3 | MIT | charset_normalizer-3.5.3.tar.gz |
| idna | 3.22 | BSD-3-Clause | idna-3.22.tar.gz |
| typing_extensions | 4.16.0 | PSF-2.0 | typing_extensions-4.16.0.tar.gz |
| packaging | 26.4 | Apache-2.0 OR BSD-2-Clause | packaging-26.4.tar.gz |
| Setuptools | 84.2.1 | MIT et licences tierces | setuptools-84.2.1.tar.gz |

### Provenance des archives

- Date de récupération : 17/12/2026
- Source : Python Package Index (PyPI)
- Site officiel : https://pypi.org/
- Type de distribution : archive source (sdist)

Les archives ont été téléchargées directement à partir des URL fournies par l'API JSON de PyPI pour chaque version précise.

Format de l'URL de consultation des métadonnées :

`https://pypi.org/pypi/NOM_DU_PAQUET/VERSION/json`

Cette méthode permet de récupérer les distributions sources sans installer ni compiler leurs dépendances.

### Vérification de l'intégrité

La taille et l'empreinte SHA-256 de chacune des douze archives supplémentaires ont été comparées aux métadonnées fournies par PyPI.

- Archives vérifiées : 12
- Archives conformes : 12
- Échecs : 0

Cette vérification confirme l'intégrité des archives téléchargées. Elle ne constitue pas une comparaison exhaustive avec les composants intégrés à l'exécutable.

## Manifeste d'intégrité SHA-256

Le fichier [SHA256SUMS.txt](SHA256SUMS.txt) centralise les empreintes SHA-256 des archives sources conservées dans ce dossier.

Le manifeste utilise le format suivant :

`empreinte_sha256  nom_du_fichier`

Il permet de vérifier l'intégrité des archives après leur téléchargement ou leur redistribution.

### Vérification sous Windows

Depuis la racine du projet, les empreintes peuvent être recalculées avec PowerShell :

```powershell
Get-ChildItem ".\third_party_sources" -File -Filter "*.tar.gz" |
    Sort-Object Name |
    ForEach-Object {
        $hash = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash
        "$($hash.ToLowerInvariant())  $($_.Name)"
    }
```

Les résultats doivent correspondre aux empreintes enregistrées dans `SHA256SUMS.txt`.

## Informations complémentaires

Les licences originales et les mentions d'attribution sont conservées dans le dossier [licenses/](../licenses/).

Les mentions légales centralisées sont disponibles dans [THIRD_PARTY_NOTICES.txt](../THIRD_PARTY_NOTICES.txt).

Les instructions de compilation et de recompilation sont disponibles dans [BUILD.md](../BUILD.md).

La présence de ces archives ne dispense pas de respecter les autres obligations relatives au code source correspondant et aux licences applicables aux composants distribués.

