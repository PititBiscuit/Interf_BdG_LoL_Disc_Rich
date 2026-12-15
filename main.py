
import time

from riot.api_client import RiotAPIClient
from discord_presence.presence_manager import DiscordPresenceManager

APPLICATION_ID = "1582263294427660310"

riot = RiotAPIClient()
discord = DiscordPresenceManager(APPLICATION_ID)

if not discord.connect():
    print("Impossible de démarrer Discord Rich Presence.")
    exit()

print("\n--- LEAGUE OF LEGENDS TRACKER ---")
print("En attente d'une partie...\n")

dernier_champion = None
erreurs_consecutives = 0

MAX_ERREURS = 3
INTERVALLE = 5

try:
    while True:
        game_data = riot.get_game_data()

        if game_data is not None:
            erreurs_consecutives = 0
            stats = riot.get_player_stats(game_data)

            if stats:
                champion = stats["champion"]

                print(
                    f"{champion} | "
                    f"{stats['kills']}/"
                    f"{stats['deaths']}/"
                    f"{stats['assists']} | "
                    f"CS : {stats['cs']}"
                )

                discord.update_presence(
                    champion=champion,
                    kills=stats["kills"],
                    deaths=stats["deaths"],
                    assists=stats["assists"],
                    game_time=stats["game_time"]
                )

                dernier_champion = champion

        else:
            erreurs_consecutives += 1

            print(
                f"API indisponible "
                f"({erreurs_consecutives}/{MAX_ERREURS})"
            )

            if erreurs_consecutives >= MAX_ERREURS:
                if dernier_champion is not None:
                    discord.rpc.clear()
                    dernier_champion = None
                    print("Présence Discord effacée.")

        time.sleep(INTERVALLE)

except KeyboardInterrupt:
    print("\nArrêt du programme...")

finally:
    discord.disconnect()
    print("Programme arrêté.")
