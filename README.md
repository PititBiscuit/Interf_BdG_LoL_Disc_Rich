# Interface BdG LoL – Discord Rich Presence

Application gratuite du Battle de Gif permettant d'afficher automatiquement vos statistiques et celles de vos prémades dans votre activité Discord lorsque vous jouez à League of Legends.

L'application fonctionne localement sur votre ordinateur et ne nécessite aucune création de compte supplémentaire ni configuration particulière de Discord Rich Presence.

## Fonctionnalités

- Détection automatique des phases du client League of Legends :
  - Lobby
  - Matchmaking
  - Confirmation de partie
  - Sélection des champions
  - Partie en cours
  - Reconnexion
  - Fin de partie (selon les données disponibles)
- Affichage du mode de jeu : Ranked Solo/Duo, Ranked Flex, Draft, Blind, ARAM, ARAM Mayhem, Arena et parties personnalisées.
- Affichage du champion, du KDA et des CS du joueur.
- Détection automatique des joueurs prémades depuis le lobby.
- Affichage des champions et des statistiques des prémades pendant la partie.
- Remplacement des Riot ID par des pseudonymes personnalisés.
- Chronomètre natif Discord synchronisé avec le temps de jeu.
- Image générique intégrée à la Rich Presence.
- Connexion et reconnexion automatiques à Discord.
- Journalisation des événements et des erreurs.
- Fonctionnement en arrière-plan dans la zone de notification Windows.
- Accès rapide aux dossiers de configuration et de journaux.
- Fermeture propre de l'application depuis son menu contextuel.

## Installation — Utilisateurs

### Prérequis

- Windows 10 ou Windows 11 (64 bits).
- League of Legends installé.
- Application Discord de bureau installée.
- Partage des activités détectées activé dans les paramètres Discord.
- Redistribuable Microsoft Visual C++ v14 (x64) suffisamment récent.

Le redistribuable Microsoft Visual C++ est déjà présent sur de nombreux ordinateurs Windows. Si l'application ne démarre pas en raison d'une DLL manquante, installer la dernière version disponible depuis le site officiel de Microsoft :

[Télécharger Microsoft Visual C++ Redistributable x64](https://aka.ms/vc14/vc_redist.x64.exe)

Les fichiers `vcruntime140.dll` et `vcruntime140_1.dll` ne sont pas inclus dans l'exécutable distribué. Le redistribuable Microsoft Visual C++ x64 doit être disponible sur le système de destination.

Aucune installation de Python, clé API Riot ou application Discord personnelle n'est nécessaire.

### Téléchargement et lancement

1. Télécharger la dernière version disponible dans la section **Releases** du dépôt GitHub.
2. Extraire intégralement l'archive téléchargée dans un dossier de votre choix.
3. Lancer `LoL-Discord-Rich-Presence.exe`.
4. Profiter de votre activité Discord personnalisée.

L'application fonctionne en arrière-plan, sans fenêtre de console ni fenêtre dans la barre des tâches.

Son icône est accessible dans la zone de notification Windows, à proximité de l'horloge. Elle peut également se trouver parmi les icônes masquées.

Discord et League of Legends peuvent être lancés avant ou après le programme.

Si Discord est fermé ou redémarré, le programme tentera automatiquement de rétablir la connexion.

### Menu de la zone de notification

Un clic droit sur l'icône permet d'accéder aux options suivantes :

- **Application active** : indique que le programme est en cours d'exécution.
- **Ouvrir la configuration** : ouvre le dossier de configuration.
- **Ouvrir les journaux** : ouvre le dossier contenant les fichiers de journalisation.
- **Quitter** : arrête proprement le programme.

Pour fermer l'application, utiliser l'option **Quitter**.

## Personnalisation

### Pseudonymes personnalisés

Le fichier `config/custom_names.txt` permet d'associer un Riot ID à un pseudonyme personnalisé.

Format :

```text
# Riot ID = Pseudonyme personnalisé

NomDuJoueur#TAG=Pseudo
AutreJoueur#TAG=AutrePseudo
```

Les correspondances ne tiennent pas compte des majuscules et minuscules dans le Riot ID.

Les lignes commençant par `#` sont ignorées.

Si aucune correspondance n'existe, le Riot ID original est affiché.

Redémarrer le programme après chaque modification du fichier.

Cette configuration est entièrement facultative.

### Configuration avancée de Discord

L'application utilise par défaut l'Application ID Discord du projet.

Les utilisateurs souhaitant utiliser leur propre application Discord peuvent créer un fichier `.env` à côté de l'exécutable :

```env
DISCORD_CLIENT_ID=TON_APPLICATION_ID
```

L'application Discord personnalisée devra disposer d'une image Rich Presence dont la clé est `leaguedeslegendes`.

Cette configuration n'est pas nécessaire pour une utilisation standard.

## Journaux et dépannage

Les événements et erreurs sont enregistrés dans :

```text
logs/tracker.log
```

Le dossier `logs/` est automatiquement créé au premier démarrage.

Les messages importants sont également affichés dans le terminal lorsque l'application est exécutée directement depuis son code source.

La version distribuée sous forme d'exécutable fonctionne sans console. Les événements et erreurs restent accessibles dans le fichier de logs.

Le dossier des logs peut être ouvert directement depuis le menu de la zone de notification.

Si la Rich Presence ne s'affiche pas :

- Vérifier que l'application Discord de bureau est ouverte.
- Vérifier que le partage des activités est activé dans Discord.
- Vérifier que le programme est toujours en cours d'exécution.
- Vérifier qu'une seule instance du programme est lancée.
- Consulter le fichier `logs/tracker.log`.

En cas de problème persistant, contacter le développeur.

Attention : les journaux peuvent contenir des Riot ID. Vérifier leur contenu avant de les partager publiquement.

## Installation — Développeurs

### Prérequis

- Windows.
- Python 3.13.
- Git (facultatif).
- League of Legends.
- Discord.

### 1. Récupérer le projet

Télécharger ou cloner le dépôt, puis ouvrir un terminal dans le dossier contenant `main.py`.

### 2. Créer un environnement virtuel (recommandé)

```powershell
python -m venv .venv
```

Activer l'environnement :

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Installer les dépendances

```powershell
python -m pip install -r requirements.txt
```

Pour installer également les outils de développement et de test :

```powershell
python -m pip install -r requirements-dev.txt
```

### 4. Préparer la configuration locale

```powershell
Copy-Item .\config\custom_names.example.txt .\config\custom_names.txt
```

Le fichier `.env` est facultatif.

### 5. Lancer le programme

```powershell
python main.py
```

Pour arrêter proprement le programme, utiliser l'option **Quitter** dans le menu de la zone de notification Windows.

## Tests

### Tests automatisés

```powershell
python -m pytest
```

La couverture des tests automatisés est actuellement limitée au logger.

### Tests manuels

Pour tester le fonctionnement de la zone de notification Windows :

```powershell
python -m tests.tray_manual
```
La couverture des tests automatisés est actuellement limitée au logger.

Les scripts de test manuels sont conservés dans le dossier `tests/`.

Ils peuvent être lancés individuellement avec :

```powershell
python -m tests.discord_manual
python -m tests.game_detector_manual
python -m tests.lcu_manual
python -m tests.lobby_manager_manual
python -m tests.player_matching_manual
python -m tests.premade_tracking_manual
```

Certains scripts nécessitent que League of Legends ou Discord soit ouvert.

## Compilation Windows

L'environnement de compilation de référence utilise Python 3.13.16 sous Windows x64 et PyInstaller 6.22.3.

Les instructions détaillées de compilation, de modification et de recompilation sont disponibles dans le fichier [BUILD.md](BUILD.md).

Les versions exactes des dépendances de l'environnement de compilation de référence sont recensées dans le fichier [requirements-build.txt](requirements-build.txt).

### Installer PyInstaller

```powershell
python -m pip install pyinstaller==6.22.3
```

### Compiler une version de développement

```powershell
python -m PyInstaller --clean --noconfirm --onedir --name "LoL-Discord-Rich-Presence" main.py
```

L'exécutable de développement est généré dans le dossier `dist/LoL-Discord-Rich-Presence/`.

### Compiler une version destinée à la distribution

```powershell
python -m PyInstaller --clean --noconfirm --distpath ".\dist\release" --workpath ".\build\release" ".\LoL-Discord-Rich-Presence-release.spec"
```

Le fichier de compilation personnalisé permet de générer un exécutable unique, sans console et sans embarquer les DLL Microsoft Visual C++ suivantes :

- `vcruntime140.dll`
- `vcruntime140_1.dll`

Le redistribuable Microsoft Visual C++ x64 doit être installé sur l'ordinateur de destination.

L'exécutable est généré dans :

```text
dist/release/LoL-Discord-Rich-Presence.exe
```

### Préparer le fichier de configuration

```powershell
New-Item -ItemType Directory -Force .\dist\release\config

Copy-Item .\config\custom_names.example.txt .\dist\release\config\custom_names.txt
```

Les fichiers de configuration et les journaux restent externes à l'exécutable.

Avant toute publication, les fichiers de licence, les mentions d'attribution et les éléments nécessaires à la mise à disposition du code source correspondant doivent également être préparés.

## Structure du projet

```text
projet_lol_game_display/
│
├── config/
│   ├── custom_names.example.txt
│   ├── settings.py
│   └── __init__.py
│
├── core/
│   ├── logger.py
│   ├── name_manager.py
│   └── __init__.py
│
├── discord_presence/
│   ├── presence_manager.py
│   └── __init__.py
│
├── riot/
│   ├── api_client.py
│   ├── game_detector.py
│   ├── lobby_manager.py
│   └── __init__.py
│
├── tray/
│   ├── tray_manager.py
│   └── __init__.py
│
├── logs/
│   └── .gitkeep
│
├── tests/
├── licenses/
│
├── third_party_sources/
│   ├── pystray-0.19.5.tar.gz
│   ├── certifi-2026.11.20.tar.gz
│   └── README.md
│
├── tools/
│   └── collect_licenses.py
│
├── .gitattributes
├── .gitignore
├── main.py
├── requirements.txt
├── requirements-dev.txt
├── requirements-build.txt
├── LoL-Discord-Rich-Presence-release.spec
├── BUILD.md
├── LICENSE
├── THIRD_PARTY_NOTICES.txt
└── README.md
```

Les fichiers `.env` et `config/custom_names.txt` sont propres à chaque utilisateur et ne sont pas destinés à être publiés dans le dépôt Git.

## Technologies utilisées

- Python 3.13
- Requests
- psutil
- pypresence 4.6.2
- python-dotenv
- pystray 0.19.5
- Pillow 13.0.0
- Pytest
- PyInstaller 6.22.3

La version de pypresence est fixée afin de garantir la compatibilité avec le correctif de détection des canaux IPC Discord sous Windows.

Pystray et Pillow permettent de gérer l'icône et le menu de la zone de notification Windows.

## Fonctionnement et confidentialité

L'application utilise les interfaces locales suivantes :

- League of Legends Live Client Data API.
- League Client Update API (LCU).
- Discord Rich Presence via RPC.

Les données sont traitées localement et transmises au client Discord pour l'affichage de l'activité.

Le projet ne dispose d'aucun serveur de collecte de données.

L'application ne modifie pas le jeu, n'automatise aucune action de jeu et ne fournit aucune assistance compétitive.

L'utilisation du LCU dépend du fonctionnement du client League of Legends. Certaines mises à jour du jeu ou de Discord peuvent nécessiter une mise à jour de l'application.

## État du projet

Application fonctionnelle en environnement local Windows.

Projet communautaire gratuit, développé pour le Battle de Gif et accessible à tous.

## Contact

Pour toute question, suggestion ou remontée de problème, contacter **_ptitbiscuit** sur Discord.

Les problèmes peuvent également être signalés dans la section Issues du dépôt GitHub.

## Mentions légales

Interface BdG LoL – Discord Rich Presence is not endorsed by Riot Games and does not reflect the views or opinions of Riot Games or anyone officially involved in producing or managing Riot Games properties. Riot Games and all associated properties are trademarks or registered trademarks of Riot Games, Inc.

Cette application est un projet communautaire indépendant, non affilié à Discord.

## Licence

Copyright (C) 2026 _ptitbiscuit

Ce projet est distribué sous licence **GNU General Public License version 3 (GPL-3.0-only)**.

Vous êtes libre d'utiliser, d'étudier, de modifier et de redistribuer ce programme, sous réserve de respecter les conditions de cette licence.

Toute redistribution du programme, modifié ou non, doit respecter les obligations de la GPL v3, notamment celles relatives à la mise à disposition du code source correspondant et à la conservation des mentions de copyright.

Ce programme est fourni sans aucune garantie, dans les limites prévues par la législation applicable.

Le texte intégral de la licence est disponible dans le fichier [LICENSE](LICENSE).

Les bibliothèques tierces utilisées par ce projet restent soumises à leurs licences respectives.

Les marques et ressources graphiques appartenant à Riot Games et Discord ne sont pas couvertes par la licence de ce projet.

### Licences des composants tiers

Les mentions légales, les informations de copyright et les références aux licences des composants tiers sont regroupées dans le fichier [THIRD_PARTY_NOTICES.txt](THIRD_PARTY_NOTICES.txt).

Les textes originaux des licences et les mentions d'attribution complémentaires sont conservés dans le dossier [licenses/](licenses/).

### Disponibilité du code source

Le code source du projet est accessible dans ce dépôt GitHub.

Les archives de sources tierces collectées, notamment celles de Pystray et de Certifi, sont disponibles dans le dossier [third_party_sources/](third_party_sources/).

Leur provenance, leurs versions et leurs empreintes SHA-256 sont documentées dans le fichier [third_party_sources/README.md](third_party_sources/README.md).

### Modification et recompilation

Les instructions permettant de compiler l'application, de modifier ses composants et de reconstruire un exécutable sont disponibles dans le fichier [BUILD.md](BUILD.md).

L'environnement de compilation de référence est défini dans le fichier [requirements-build.txt](requirements-build.txt).

Le fichier [LoL-Discord-Rich-Presence-release.spec](LoL-Discord-Rich-Presence-release.spec) contient la configuration PyInstaller destinée à la distribution.