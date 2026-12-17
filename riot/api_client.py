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
