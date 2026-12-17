# Interface BdG LoL - Discord Rich Presence
# Copyright (C) 2026 _ptitbiscuit
#
# SPDX-License-Identifier: GPL-3.0-only
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 3
# as published by the Free Software Foundation.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
# See the GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.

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
