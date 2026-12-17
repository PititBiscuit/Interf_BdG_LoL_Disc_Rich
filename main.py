
import time

from riot.api_client import RiotAPIClient
from riot.lobby_manager import LobbyManager
from discord_presence.presence_manager import DiscordPresenceManager
from riot.game_detector import GameDetector
from core.logger import logger
from core.name_manager import NameManager
import os
from dotenv import load_dotenv

load_dotenv()

APPLICATION_ID = os.getenv("DISCORD_CLIENT_ID")

if not APPLICATION_ID:
    raise ValueError("DISCORD_CLIENT_ID absent du fichier .env")

riot = RiotAPIClient()
lobby = LobbyManager()
game_detector = GameDetector(lobby)
discord = DiscordPresenceManager(APPLICATION_ID)
name_manager = NameManager()

if not discord.connect():
    logger.error("Impossible de démarrer Discord Rich Presence.")
    exit()

logger.info("\n--- LEAGUE OF LEGENDS TRACKER ---")
logger.info("En attente d'une partie...\n")

dernier_champion = None
erreurs_consecutives = 0

# Liste des membres du groupe récupérée avant le lancement
premades_memorises = []

MAX_ERREURS = 3
INTERVALLE = 5


def normaliser_riot_id(riot_id):
    return riot_id.strip().casefold()


def recuperer_premades_en_partie(game_data):
    """Retrouve uniquement les membres du groupe dans la partie."""

    active_player = game_data.get("activePlayer", {})
    riot_id_local = active_player.get("riotId", "")

    identifiants_premades = {
        normaliser_riot_id(
            f"{joueur['game_name']}#{joueur['tag_line']}"
        )
        for joueur in premades_memorises
    }

    resultats = []

    for joueur in game_data.get("allPlayers", []):
        riot_id = joueur.get("riotId", "")

        if not riot_id:
            continue

        identifiant = normaliser_riot_id(riot_id)

        # Ne pas afficher le joueur local
        if identifiant == normaliser_riot_id(riot_id_local):
            continue

        # Ne conserver que les membres du groupe prémade
        if identifiant not in identifiants_premades:
            continue

        scores = joueur.get("scores", {})

        resultats.append({
            "riot_id": riot_id,
            "display_name": name_manager.get_display_name(riot_id),
            "champion": joueur.get("championName", "Inconnu"),
            "kills": scores.get("kills", 0),
            "deaths": scores.get("deaths", 0),
            "assists": scores.get("assists", 0)
        })

    return resultats[:4]


try:
    while True:
        game_data = riot.get_game_data()
        game_status = game_detector.detect()
        if game_data is None:
            if game_status["phase"] not in ("InProgress", "Reconnect"):
                discord.update_status_presence(
                    game_status["status"]
                )

        logger.info(
            f"Phase : {game_status['phase']} | "
            f"Statut : {game_status['status']} | "
            f"Queue ID : {game_status['queue_id']}"
        )

        if game_data is not None:
            erreurs_consecutives = 0
            stats = riot.get_player_stats(game_data)

            if stats:
                champion = stats["champion"]

                premades = recuperer_premades_en_partie(game_data)

                logger.info(
                    f"{champion} | "
                    f"{stats['kills']}/"
                    f"{stats['deaths']}/"
                    f"{stats['assists']} | "
                    f"CS : {stats['cs']}"
                )

                for joueur in premades:
                    logger.info(
                        f"Prémade : {joueur['riot_id']} | "
                        f"{joueur['champion']} | "
                        f"{joueur['kills']}/"
                        f"{joueur['deaths']}/"
                        f"{joueur['assists']}"
                    )

                discord.update_presence(
                    champion=champion,
                    status=game_status["status"],
                    kills=stats["kills"],
                    deaths=stats["deaths"],
                    assists=stats["assists"],
                    game_time=stats["game_time"],
                    creep_score=stats["cs"],
                    premades=premades
                )

                dernier_champion = champion

        else:
            if game_status["phase"] in ("InProgress", "Reconnect"):
                erreurs_consecutives += 1

                logger.warning(
                    f"API Live Client indisponible "
                    f"({erreurs_consecutives}/{MAX_ERREURS})"
                )
            else:
                erreurs_consecutives = 0

            # Tant que nous sommes dans le lobby,
            # mémoriser les membres du groupe.
            try:
                nouveaux_premades = lobby.get_premade_players()

                if nouveaux_premades:
                    nouveaux_ids = {
                        normaliser_riot_id(
                            f"{joueur['game_name']}#{joueur['tag_line']}"
                        )
                        for joueur in nouveaux_premades
                    }

                    anciens_ids = {
                        normaliser_riot_id(
                            f"{joueur['game_name']}#{joueur['tag_line']}"
                        )
                        for joueur in premades_memorises
                    }

                    if nouveaux_ids != anciens_ids:
                        premades_memorises = nouveaux_premades

                        logger.info("--- PRÉMADES MÉMORISÉES ---")

                        for joueur in premades_memorises:
                            logger.info(
                                f"{joueur['game_name']}#{joueur['tag_line']}"
                            )

            except Exception as error:
                logger.exception("Récupération du lobby impossible :")

            
            if erreurs_consecutives >= MAX_ERREURS:
                if dernier_champion is not None:
                    dernier_champion = None
                    premades_memorises = []
                    logger.info("Fin de partie détectée.")


        time.sleep(INTERVALLE)

except KeyboardInterrupt:
    logger.info("\nArrêt du programme...")

finally:
    discord.disconnect()
    logger.info("Programme arrêté.")
