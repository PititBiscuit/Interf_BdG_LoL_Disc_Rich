
from riot.api_client import RiotAPIClient
from riot.lobby_manager import LobbyManager

lobby = LobbyManager()
api = RiotAPIClient()

print("\n--- RÉCUPÉRATION DE LA PARTY ---")

premades = lobby.get_premade_players()

premade_ids = {
    f'{p["game_name"]}#{p["tag_line"]}'.casefold()
    for p in premades
}

for player in premades:
    print(f'{player["game_name"]}#{player["tag_line"]}')

print("\n--- CORRESPONDANCE AVEC LA PARTIE ---")

game_data = api.get_game_data()

if not game_data:
    print("Aucune partie détectée.")
else:
    found = 0

    for player in game_data.get("allPlayers", []):
        riot_id = player.get("riotId", "")
        
        if riot_id.casefold() in premade_ids:
            found += 1
            print(
                "PRÉMADE :",
                riot_id,
                "| Champion :",
                player.get("championName")
            )

    print(f"\nNombre de prémades retrouvés : {found}")

lobby.close()
