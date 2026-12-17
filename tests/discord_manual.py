
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from discord_presence.presence_manager import DiscordPresenceManager

# Remplace cette valeur par ton Application ID Discord
APPLICATION_ID = "1582263294427660310"

discord = DiscordPresenceManager(APPLICATION_ID)

if discord.connect():
    discord.update_presence(
        champion="Ashe",
        kills=3,
        deaths=1,
        assists=5,
        game_time=600
    )

    input("Rich Presence active ! Appuie sur Entrée pour quitter.")

    discord.disconnect()
