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

#api League Client Update (LCU) pour récupérer les informations du lobby et des joueurs
import psutil
import requests
import urllib3
from core.logger import logger


urllib3.disable_warnings(
    urllib3.exceptions.InsecureRequestWarning
)


class LobbyManager:

    def __init__(self):
        self.app_port = None
        self.auth_token = None

        self.session = requests.Session()
        self.session.verify = False

    def find_lcu_connection(self):
        """Récupère les paramètres de connexion du client Riot."""

        self.app_port = None
        self.auth_token = None

        for process in psutil.process_iter(["name", "cmdline"]):
            try:
                name = process.info["name"] or ""

                if name.lower() in (
                    "leagueclient.exe",
                    "leagueclientux.exe"
                ):
                    arguments = process.info["cmdline"] or []

                    for argument in arguments:
                        if argument.startswith("--app-port="):
                            self.app_port = argument.split("=", 1)[1]

                        elif argument.startswith("--remoting-auth-token="):
                            self.auth_token = argument.split("=", 1)[1]

                    if self.app_port and self.auth_token:
                        self.session.auth = (
                            "riot",
                            self.auth_token
                        )
                        return True

            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue

        return False

    def get_lobby_members(self):
        """Récupère les membres du lobby."""

        if not self.find_lcu_connection():
            logger.debug("Connexion LCU introuvable.")
            return []

        url = (
            f"https://127.0.0.1:{self.app_port}"
            "/lol-lobby/v2/lobby/members"
        )

        try:
            response = self.session.get(
                url,
                timeout=5
            )
            response.raise_for_status()

            return response.json()

        except requests.RequestException as error:
            logger.debug("Erreur récupération du lobby : %s", error)
            return []

    def get_player_identity(self, puuid):
        """Récupère le Riot ID d'un joueur grâce à son PUUID."""

        url = (
            f"https://127.0.0.1:{self.app_port}"
            f"/lol-summoner/v2/summoners/puuid/{puuid}"
        )

        try:
            response = self.session.get(
                url,
                timeout=5
            )
            response.raise_for_status()

            data = response.json()

            return {
                "puuid": data.get("puuid"),
                "game_name": data.get("gameName"),
                "tag_line": data.get("tagLine")
            }

        except requests.RequestException as error:
            logger.debug("Erreur identification joueur : %s", error)
            return None

    def get_premade_players(self):
        """Retourne les joueurs présents dans le lobby."""

        members = self.get_lobby_members()

        premade_players = []

        for member in members:

            if member.get("isBot"):
                continue

            puuid = member.get("puuid")

            if not puuid:
                continue

            identity = self.get_player_identity(puuid)

            if identity is None:
                continue

            player = {
                "puuid": identity["puuid"],
                "game_name": identity["game_name"],
                "tag_line": identity["tag_line"],
                "position": member.get("firstPositionPreference")
            }

            premade_players.append(player)

        return premade_players

    def close(self):
        """Ferme la session HTTP."""

        self.session.close()
