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

import os
import sys
import time

from pypresence import Presence
import pypresence.baseclient as baseclient

from core.logger import logger


def get_windows_ipc_path(pipe=None):
    """Détecte les canaux IPC Discord sous Windows."""

    try:
        with os.scandir(r"\\?\pipe") as entries:
            for entry in entries:
                if pipe is None:
                    if not entry.name.startswith("discord-ipc-"):
                        continue
                elif entry.name != f"discord-ipc-{pipe}":
                    continue

                try:
                    if baseclient.get_ipc_path_original_test(entry.path):
                        return entry.path
                except OSError:
                    continue

    except OSError as error:
        logger.debug("Erreur de détection IPC Discord : %s", error)

    return None


if sys.platform == "win32":
    from pypresence.utils import test_ipc_path

    baseclient.get_ipc_path_original_test = test_ipc_path
    baseclient.get_ipc_path = get_windows_ipc_path



class DiscordPresenceManager:

 
    def __init__(self, application_id):
        self.application_id = application_id
        self.rpc = None
        self.connected = False
        self.last_connection_attempt = float("-inf")
        self.reconnect_interval = 5

    def connect(self):
        if self.connected:
            return True

        current_time = time.monotonic()

        if current_time - self.last_connection_attempt < self.reconnect_interval:
            return False

        self.last_connection_attempt = current_time

        try:
            self.rpc = Presence(self.application_id)
            self.rpc.connect()
            self.connected = True

            logger.info("Connexion à Discord réussie !")
            return True

        except Exception as error:
            self.connected = False

            if self.rpc is not None:
                try:
                    self.rpc.close()
                except Exception:
                    pass

            self.rpc = None

            logger.warning(
                "Discord indisponible : %s",
                error
            )

            return False


    def update_presence(
        self,
        champion,
        kills,
        deaths,
        assists,
        game_time,
        creep_score=0,
        premades=None,
        status="En partie"
    ):

        if not self.connected:
            return

        try:
            # Première ligne : statut et statistiques locales
            details = (
                f"{status} | {champion} - "
                f"{kills}/{deaths}/{assists} - "
                f"{creep_score} CS"
            )

            # Deuxième ligne : statistiques des prémades
            premades = premades or []
            premade_parts = []

            for player in premades:
                display_name = player.get(
                    "display_name",
                    player.get("riot_id", "Inconnu")
                )
                champion_name = player.get("champion", "Inconnu")
                player_kills = player.get("kills", 0)
                player_deaths = player.get("deaths", 0)
                player_assists = player.get("assists", 0)

                premade_text = (
                    f"{display_name} - {champion_name} - "
                    f"{player_kills}/{player_deaths}/{player_assists}"
                )

                premade_parts.append(premade_text)

            state = (
                " | ".join(premade_parts)
                if premade_parts
                else "Aucun prémade"
            )

            # Limites Discord
            details = details[:128]
            state = state[:128]

            # Chronomètre natif Discord
            start_timestamp = int(time.time() - game_time)

            self.rpc.update(
                details=details,
                state=state,
                large_image="leaguedeslegendes",
                large_text="League of Legends",
                start=start_timestamp
            )

        except Exception as error:
            logger.warning(
                "Échec de la mise à jour Discord : %s",
                error
            )
            self.disconnect()

    
    def update_status_presence(self, status):
        """Affiche le statut du client LoL avant le lancement d'une partie."""

        if not self.connected:
            return

        try:
            self.rpc.update(
                details=status[:128],
                state=state,
                large_image="leaguedeslegendes",
                large_text="League of Legends",
                start=start_timestamp
            )

        except Exception as error:
            logger.warning(
                "Échec de la mise à jour Discord : %s",
                error
            )
            self.disconnect()

    
    def disconnect(self):
        was_connected = self.connected

        try:
            if self.rpc is not None:
                self.rpc.close()

        except Exception as error:
            logger.debug(
                "Erreur lors de la fermeture RPC : %s",
                error
            )

        finally:
            self.rpc = None
            self.connected = False

            if was_connected:
                logger.info("Déconnexion de Discord.")

