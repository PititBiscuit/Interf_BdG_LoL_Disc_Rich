# Compilation et modification de l'application

Interface BdG LoL – Discord Rich Presence

Copyright (C) 2026 _ptitbiscuit

Licence : GPL-3.0-only

## 1. Prérequis

- Windows 10 ou Windows 11 x64.

- Python 3.13.16.

- Microsoft Visual C++ Redistributable v14 x64.

- Code source correspondant à la version de l'application distribuée.

Les commandes suivantes doivent être exécutées dans PowerShell, depuis la racine du projet.

## 2. Préparation de l'environnement

Créer un environnement Python virtuel indépendant :

```powershell

python -m venv ".\.venv"

```

Installer les dépendances de compilation :

```powershell

& ".\.venv\Scripts\python.exe" -m pip install -r ".\requirements-build.txt"

```

Vérifier leur cohérence :

```powershell

& ".\.venv\Scripts\python.exe" -m pip check

```

## 3. Compilation de l'application

```powershell

& ".\.venv\Scripts\python.exe" -m PyInstaller `

    --clean `

    --noconfirm `

    --distpath ".\dist\release" `

    --workpath ".\build\release" `

    ".\LoL-Discord-Rich-Presence-release.spec"

```

L'exécutable généré se trouve dans :

```text

dist/release/LoL-Discord-Rich-Presence.exe

```

## 4. Modification de Pystray

L'application utilise Pystray 0.19.5, distribué sous licence LGPL-3.0-or-later.

Les sources originales de cette bibliothèque sont disponibles dans :

```text

third_party_sources/pystray-0.19.5.tar.gz

```

Le fichier `third_party_sources/README.md` documente leur provenance et leur empreinte SHA-256.

Après installation des dépendances, les fichiers Python de Pystray peuvent être modifiés dans :

```text

.venv/Lib/site-packages/pystray/

```

L'utilisateur peut également remplacer ces fichiers par une version modifiée compatible, issue des sources fournies.

Une fois les modifications effectuées, exécuter de nouveau la commande de compilation présentée à la section 3.

Ne pas réinstaller les dépendances entre la modification de Pystray et la recompilation si cette réinstallation risque d'écraser les modifications.

## 5. Validation technique

La possibilité de recompiler l'application avec une version modifiée de Pystray a été vérifiée le 17 décembre 2026.

Le test a consisté à modifier la propriété `text` dans le fichier `_base.py` de Pystray afin d'ajouter un préfixe identifiable à un élément du menu contextuel.

La recompilation a réussi et la modification était visible dans l'exécutable généré.

Les autres fonctionnalités testées sont restées opérationnelles.

Aucune modification du code source de l'application n'a été nécessaire.

La bibliothèque originale a été restaurée après validation.

## 6. Licences et droits des utilisateurs

Les utilisateurs peuvent modifier et recompiler l'application conformément aux licences applicables.

Aucune disposition propre à ce projet ne restreint les droits accordés par la LGPL, notamment la modification de Pystray et l'ingénierie inverse nécessaire au débogage de ces modifications.

Les textes des licences des composants tiers sont disponibles dans le dossier `licenses/`.

Le code source de l'application est distribué sous licence GPL-3.0-only.

## 7. Limites de reproductibilité

Les versions des dépendances de compilation sont définies dans `requirements-build.txt`.

Cette procédure permet de reconstruire un exécutable fonctionnel, mais ne garantit pas une identité binaire stricte avec l'exécutable initialement distribué.
