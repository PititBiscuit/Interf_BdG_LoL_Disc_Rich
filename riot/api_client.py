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

#API Riot Live Client Data (LCD) pour récupérer les informations du jeu et des joueurs
import requests
import urllib3
from core.logger import logger

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


class RiotAPIClient:
    BASE_URL = "https://127.0.0.1:2999"

    def get_game_data(self):
        url = f"{self.BASE_URL}/liveclientdata/allgamedata"

        try:
            response = requests.get(
                url,
                verify=False,
                timeout=3
            )
            response.raise_for_status()
            return response.json()

        except requests.exceptions.RequestException as error:
            logger.debug("API Riot Live Client indisponible : %s", error)
            return None

    def get_player_stats(self, game_data):
        if game_data is None:
            return None

        player_id = game_data["activePlayer"]["riotId"]

        for player in game_data["allPlayers"]:
            if player["riotId"] == player_id:
                return {
                    "champion": player["championName"],
                    "level": player["level"],
                    "kills": player["scores"]["kills"],
                    "deaths": player["scores"]["deaths"],
                    "assists": player["scores"]["assists"],
                    "cs": player["scores"]["creepScore"],
                    "game_time": game_data["gameData"]["gameTime"]
                }

        return None
