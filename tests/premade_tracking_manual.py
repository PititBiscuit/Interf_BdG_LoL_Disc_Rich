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

import time

from riot.api_client import RiotAPIClient
from riot.lobby_manager import LobbyManager


lobby = LobbyManager()
api = RiotAPIClient()

try:
    # 1. Récupération de la party
    print("\n--- RÉCUPÉRATION DE LA PARTY ---")

    premades = lobby.get_premade_players()

    if not premades:
        print("Aucun joueur détecté dans la party.")
        raise SystemExit

    # 2. Mémorisation des Riot ID
    premade_ids = {
        f'{p["game_name"]}#{p["tag_line"]}'.casefold()
        for p in premades
    }

    print("\n--- PARTY MÉMORISÉE ---")

    for player in premades:
        print(f'{player["game_name"]}#{player["tag_line"]}')

    print("\nEn attente du lancement de la partie...")

    # 3. Attente de la partie
    while True:
        game_data = api.get_game_data()

        if not game_data:
            print("Partie non détectée. Nouvelle tentative dans 5 secondes...")
            time.sleep(5)
            continue

        print("\n--- PARTIE DÉTECTÉE ---")

        active_player = game_data.get("activePlayer", {})
        local_riot_id = active_player.get("riotId", "").casefold()

        print("\n--- STATISTIQUES DES PRÉMADES ---")

        found = 0

        for player in game_data.get("allPlayers", []):

            riot_id = player.get("riotId", "")

            if riot_id.casefold() not in premade_ids:
                continue

            # Ne pas afficher le joueur local comme prémade
            if riot_id.casefold() == local_riot_id:
                continue

            scores = player.get("scores", {})

            kills = scores.get("kills", 0)
            deaths = scores.get("deaths", 0)
            assists = scores.get("assists", 0)

            champion = player.get("championName", "Inconnu")

            game_name = player.get("riotIdGameName", riot_id)

            print(
                f"{game_name} - {champion} - "
                f"{kills}/{deaths}/{assists}"
            )

            found += 1

        print(f"\nNombre de coéquipiers prémades retrouvés : {found}")

        break

finally:
    lobby.close()
