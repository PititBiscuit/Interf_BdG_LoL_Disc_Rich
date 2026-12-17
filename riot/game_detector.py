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

from core.logger import logger

class GameDetector:
    """Détecte la phase et le mode de jeu League of Legends."""

    QUEUE_TYPES = {
        400: "Draft",
        430: "Blind",
        420: "Ranked Solo/Duo",
        440: "Ranked Flex",
        450: "ARAM",
        1700: "Arena",
        1710: "Arena",
        1740: "Arena Bravery",
        2400: "ARAM Mayhem",
        3100: "Custom",
    }

    def __init__(self, lobby_manager):
        self.lobby = lobby_manager
        self.last_queue_id = None
        self.last_status = None

    def _ensure_connection(self):
        if not self.lobby.app_port or not self.lobby.auth_token:
            return self.lobby.find_lcu_connection()
        return True

    def _get_endpoint(self, endpoint):
        if not self._ensure_connection():
            return None

        url = (
            f"https://127.0.0.1:{self.lobby.app_port}"
            f"{endpoint}"
        )

        try:
            response = self.lobby.session.get(
                url,
                timeout=5
            )
            response.raise_for_status()
            return response.json()

        except Exception as error:
            logger.debug("Erreur Game Detector : %s", error)
            return None

    def get_gameflow_phase(self):
        return self._get_endpoint(
            "/lol-gameflow/v1/gameflow-phase"
        )

    def get_gameflow_session(self):
        return self._get_endpoint(
            "/lol-gameflow/v1/session"
        )

    def get_lobby_data(self):
        return self._get_endpoint(
            "/lol-lobby/v2/lobby"
        )

    def get_queue_name(self, queue_id):
        if queue_id == 0:
            return "Custom"

        return self.QUEUE_TYPES.get(
            queue_id,
            f"Mode inconnu ({queue_id})"
        )

    def detect(self):
        phase = self.get_gameflow_phase()

        if phase is None:
            return {
                "phase": "UNKNOWN",
                "status": "Inconnu",
                "queue_id": self.last_queue_id
            }

        if phase == "None":
            self.last_queue_id = None
            self.last_status = None

            return {
                "phase": phase,
                "status": "Lobby",
                "queue_id": None
            }
        
        if phase == "Matchmaking":
            return {
                "phase": phase,
                "status": "En matchmaking",
                "queue_id": self.last_queue_id
            }
        
        if phase == "ReadyCheck":
            return {
                "phase": phase,
                "status": "Ready Check",
                "queue_id": self.last_queue_id
            }

        if phase == "ChampSelect":
            lobby_data = self.get_lobby_data()

            if lobby_data:
                queue_id = (
                    lobby_data.get("gameConfig", {})
                    .get("queueId")
                )

                if queue_id is not None:
                    self.last_queue_id = queue_id
                    self.last_status = self.get_queue_name(queue_id)

            return {
                "phase": phase,
                "status": "Champ Select",
                "queue_id": self.last_queue_id
            }


        if phase in ("InProgress", "Reconnect"):
            session = self.get_gameflow_session()

            if session:
                game_data = session.get("gameData", {})
                queue = game_data.get("queue", {})

                if (
                    game_data.get("isCustomGame")
                    or queue.get("isCustom")
                ):
                    self.last_status = "Custom"

                else:
                    queue_id = queue.get("id")

                    if queue_id is not None:
                        self.last_queue_id = queue_id
                        self.last_status = self.get_queue_name(
                            queue_id
                        )
        

            return {
                "phase": phase,
                "status": self.last_status or "Partie en cours",
                "queue_id": self.last_queue_id
            }
        if phase == "PreEndOfGame":
            return {
                "phase": phase,
                "status": "Fin de partie",
                "queue_id": self.last_queue_id
            }

        return {
            "phase": phase,
            "status": phase,
            "queue_id": self.last_queue_id
        }
