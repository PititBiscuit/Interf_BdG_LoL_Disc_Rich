
import time

from riot.api_client import RiotAPIClient
from riot.lobby_manager import LobbyManager
from discord_presence.presence_manager import DiscordPresenceManager
from riot.game_detector import GameDetector

APPLICATION_ID = "1582263294427660310"

riot = RiotAPIClient()
lobby = LobbyManager()
game_detector = GameDetector(lobby)
discord = DiscordPresenceManager(APPLICATION_ID)

if not discord.connect():
    print("Impossible de démarrer Discord Rich Presence.")
    exit()

print("\n--- LEAGUE OF LEGENDS TRACKER ---")
print("En attente d'une partie...\n")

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

        print(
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

                print(
                    f"{champion} | "
                    f"{stats['kills']}/"
                    f"{stats['deaths']}/"
                    f"{stats['assists']} | "
                    f"CS : {stats['cs']}"
                )

                for joueur in premades:
                    print(
                        f"Prémade : {joueur['riot_id']} | "
                        f"{joueur['champion']} | "
                        f"{joueur['kills']}/"
                        f"{joueur['deaths']}/"
                        f"{joueur['assists']}"
                    )

                discord.update_presence(
                    champion=champion,
                    kills=stats["kills"],
                    deaths=stats["deaths"],
                    assists=stats["assists"],
                    game_time=stats["game_time"],
                    creep_score=stats["cs"],
                    premades=premades
                )

                dernier_champion = champion

        else:
            erreurs_consecutives += 1

            print(
                f"API indisponible "
                f"({erreurs_consecutives}/{MAX_ERREURS})"
            )

            # Tant que nous sommes dans le lobby,
            # mémoriser les membres du groupe.
            try:
                nouveaux_premades = lobby.get_premade_players()

                if nouveaux_premades:
                    premades_memorises = nouveaux_premades

                    print("\n--- PRÉMADES MÉMORISÉES ---")

                    for joueur in premades_memorises:
                        print(
                            f"{joueur['game_name']}#"
                            f"{joueur['tag_line']}"
                        )

            except Exception as error:
                print("Récupération du lobby impossible :", error)

            
            if erreurs_consecutives >= MAX_ERREURS:
                if dernier_champion is not None:
                    dernier_champion = None
                    premades_memorises = []
                    print("Fin de partie détectée.")


        time.sleep(INTERVALLE)

except KeyboardInterrupt:
    print("\nArrêt du programme...")

finally:
    discord.disconnect()
    print("Programme arrêté.")
