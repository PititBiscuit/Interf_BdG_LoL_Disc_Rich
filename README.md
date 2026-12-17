# Interface BdG LoL – Discord Rich Presence

Application du Battle de Gif en Python permettant d'afficher automatiquement vos stats et celles de vos amis dans votre partie de Lol sur votre activité Discord

## Fonctionnalités

- Détection automatique des phases du client League of Legends :
  - Lobby
  - Matchmaking
  - Confirmation de partie
  - Champ de sélection des champions
  - Partie en cours
  - Reconnexion
  - Fin de partie (selon les données disponibles)
- Affichage du mode de jeu : Ranked Solo/Duo, Ranked Flex, Draft, Blind, ARAM, Arena et parties personnalisées.
- Affichage du champion, du KDA et des CS du joueur.
- Détection automatique des joueurs prémades depuis le lobby.
- Affichage des statistiques des prémades pendant la partie.
- Remplacement des Riot ID par des pseudonymes personnalisés.
- Chronomètre natif Discord synchronisé avec le temps de jeu.
- Journalisation des événements et erreurs dans `logs/tracker.log`.

## Prérequis

- Windows 10 ou Windows 11.
- Python 3.13 ou version compatible.
- League of Legends installé et lancé.
- Discord installé et ouvert.
- Une application créée dans le [Discord Developer Portal](https://discord.com/developers/applications).

Dans les paramètres Discord, l'option de partage des activités détectées doit être activée.

## Installation

### 1. Récupérer le projet

Télécharger ou cloner le dépôt, puis ouvrir un terminal dans le dossier du projet.

### 2. Créer un environnement virtuel (recommandé)

```powershell
python -m venv .venv
```

L'activer :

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

## Configuration

### 1. Discord Application ID

Créer une application dans le Discord Developer Portal et récupérer son Application ID.

À la racine du projet, créer un fichier `.env` :

```env
DISCORD_CLIENT_ID=TON_APPLICATION_ID
```

Remplacer `TON_APPLICATION_ID` par l'identifiant de l'application Discord.

Les images Rich Presence doivent également être configurées dans les ressources de l'application Discord. Les clés des images de champions doivent correspondre aux noms utilisés par le programme.
Une image est inclue dans la racine du dossier d'installation, pour l'avoir, il suffit de l'upload sur votre application discord
Pour toute question, contacter _ptitbiscuit sur Discord.

### 2. Pseudonymes personnalisés

Le fichier `config/custom_names.txt` permet d'associer un Riot ID à un pseudonyme personnalisé.

Format :

```text
# Riot ID = Pseudonyme personnalisé

NomDuJoueur#TAG=Pseudo
AutreJoueur#TAG=AutrePseudo
```

Les correspondances ne tiennent pas compte des majuscules et minuscules dans le Riot ID.

Si aucune correspondance n'existe, le Riot ID original est affiché.

## Lancement

Depuis la racine du projet :

```powershell
python main.py
```

L'application doit être lancée pendant que le client League of Legends et Discord sont ouverts.

Pour arrêter le programme, utiliser `Ctrl + C`.

## Tests

Lancer les tests automatisés (il n'y a que le test du logger xD):

```powershell
python -m pytest
```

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

Attention : certains scripts nécessitent que le client League of Legends ou Discord soit ouvert.

## Journaux

Les événements et erreurs sont enregistrés dans :

```text
logs/tracker.log
```

Les messages importants sont également affichés dans le terminal.

## Structure du projet

```text
projet_lol_game_display/
│
├── config/
│   ├── custom_names.txt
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
├── logs/
├── tests/
│
├── .env
├── .gitignore
├── main.py
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

## Modules utilisées

- Python
- Requests
- psutil
- PyPresence
- python-dotenv
- Pytest

## État du projet

Application fonctionnelle en environnement local Windows, déploiement de 1ère version sous format .exe

## Licence

Projet personnel. Toute redistribution devra respecter les conditions d'utilisation des bibliothèques et services utilisés.