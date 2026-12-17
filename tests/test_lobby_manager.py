
from riot.lobby_manager import LobbyManager

lobby = LobbyManager()

try:
    players = lobby.get_premade_players()

    print("\n--- PRÉMADES DÉTECTÉES ---")

    if not players:
        print("Aucun joueur détecté.")

    for player in players:
        print(
            f"{player['game_name']}#{player['tag_line']} "
            f"| Rôle : {player['position']} "
            f"| PUUID : {player['puuid']}"
        )

    print(f"\nTotal : {len(players)} joueur(s)")

finally:
    lobby.close()
