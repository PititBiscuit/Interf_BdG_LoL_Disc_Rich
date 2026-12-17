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
