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

import asyncio
import os
import sys
from pathlib import Path
from threading import Thread, Event

from dotenv import load_dotenv

from riot.api_client import RiotAPIClient
from riot.lobby_manager import LobbyManager
from riot.game_detector import GameDetector
from discord_presence.presence_manager import DiscordPresenceManager
from core.logger import logger
from core.name_manager import NameManager
from tray.tray_manager import TrayManager


if getattr(sys, "frozen", False):
    BASE_DIR = Path(sys.executable).resolve().parent
else:
    BASE_DIR = Path(__file__).resolve().parent


load_dotenv(BASE_DIR / ".env")

DEFAULT_APPLICATION_ID = "1582263294427660310"

APPLICATION_ID = (
    os.getenv("DISCORD_CLIENT_ID")
    or DEFAULT_APPLICATION_ID
)

MAX_ERREURS = 3
INTERVALLE = 5


def normaliser_riot_id(riot_id):
    return riot_id.strip().casefold()


def recuperer_premades_en_partie(
    game_data,
    premades_memorises,
    name_manager
):
    """Retrouve uniquement les membres du groupe dans la partie."""

    active_player = game_data.get("activePlayer", {})
    riot_id_local = active_player.get("riotId", "")

    identifiants_premades = {
        normaliser_riot_id(
            f"{joueur['game_name']}#{joueur['tag_line']}"
        )
        for joueur in premades_memorises
    }

    resultats = []

    for joueur in game_data.get("allPlayers", []):
        riot_id = joueur.get("riotId", "")

        if not riot_id:
            continue

        identifiant = normaliser_riot_id(riot_id)

        # Ne pas afficher le joueur local
        if identifiant == normaliser_riot_id(riot_id_local):
            continue

        # Ne conserver que les membres du groupe prémade
        if identifiant not in identifiants_premades:
            continue

        scores = joueur.get("scores", {})

        resultats.append({
            "riot_id": riot_id,
            "display_name": name_manager.get_display_name(riot_id),
            "champion": joueur.get("championName", "Inconnu"),
            "kills": scores.get("kills", 0),
            "deaths": scores.get("deaths", 0),
            "assists": scores.get("assists", 0)
        })

    return resultats[:4]


def run_tracker(stop_event):
    """Exécute le tracker dans un thread indépendant."""

    # Boucle asyncio nécessaire à pypresence
    # dans le thread secondaire.
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

    discord = None

    try:
        riot = RiotAPIClient()
        lobby = LobbyManager()
        game_detector = GameDetector(lobby)
        discord = DiscordPresenceManager(APPLICATION_ID)
        name_manager = NameManager()

        if not discord.connect():
            logger.info("En attente du démarrage de Discord...")

        logger.info("\n--- LEAGUE OF LEGENDS TRACKER ---")
        logger.info("En attente d'une partie...\n")

        dernier_champion = None
        erreurs_consecutives = 0
        premades_memorises = []

        while not stop_event.is_set():

            # Reconnexion automatique à Discord
            if not discord.connected:
                discord.connect()

            game_data = riot.get_game_data()
            game_status = game_detector.detect()

            if game_data is None:
                if game_status["phase"] not in (
                    "InProgress",
                    "Reconnect"
                ):
                    discord.update_status_presence(
                        game_status["status"]
                    )

            logger.info(
                f"Phase : {game_status['phase']} | "
                f"Statut : {game_status['status']} | "
                f"Queue ID : {game_status['queue_id']}"
            )

            if game_data is not None:
                erreurs_consecutives = 0
                stats = riot.get_player_stats(game_data)

                if stats:
                    champion = stats["champion"]

                    premades = recuperer_premades_en_partie(
                        game_data,
                        premades_memorises,
                        name_manager
                    )

                    logger.info(
                        f"{champion} | "
                        f"{stats['kills']}/"
                        f"{stats['deaths']}/"
                        f"{stats['assists']} | "
                        f"CS : {stats['cs']}"
                    )

                    for joueur in premades:
                        logger.info(
                            f"Prémade : {joueur['riot_id']} | "
                            f"{joueur['champion']} | "
                            f"{joueur['kills']}/"
                            f"{joueur['deaths']}/"
                            f"{joueur['assists']}"
                        )

                    discord.update_presence(
                        champion=champion,
                        status=game_status["status"],
                        kills=stats["kills"],
                        deaths=stats["deaths"],
                        assists=stats["assists"],
                        game_time=stats["game_time"],
                        creep_score=stats["cs"],
                        premades=premades
                    )

                    dernier_champion = champion

            else:
                if game_status["phase"] in (
                    "InProgress",
                    "Reconnect"
                ):
                    erreurs_consecutives += 1

                    logger.warning(
                        f"API Live Client indisponible "
                        f"({erreurs_consecutives}/{MAX_ERREURS})"
                    )
                else:
                    erreurs_consecutives = 0

                # Mémoriser les membres du groupe.
                try:
                    nouveaux_premades = lobby.get_premade_players()

                    if nouveaux_premades:
                        nouveaux_ids = {
                            normaliser_riot_id(
                                f"{joueur['game_name']}#{joueur['tag_line']}"
                            )
                            for joueur in nouveaux_premades
                        }

                        anciens_ids = {
                            normaliser_riot_id(
                                f"{joueur['game_name']}#{joueur['tag_line']}"
                            )
                            for joueur in premades_memorises
                        }

                        if nouveaux_ids != anciens_ids:
                            premades_memorises = nouveaux_premades

                            logger.info(
                                "--- PRÉMADES MÉMORISÉES ---"
                            )

                            for joueur in premades_memorises:
                                logger.info(
                                    f"{joueur['game_name']}#{joueur['tag_line']}"
                                )

                except Exception:
                    logger.exception(
                        "Récupération du lobby impossible :"
                    )

                if erreurs_consecutives >= MAX_ERREURS:
                    if dernier_champion is not None:
                        dernier_champion = None
                        premades_memorises = []

                        logger.info("Fin de partie détectée.")

            # Attente interruptible par le signal d'arrêt.
            stop_event.wait(INTERVALLE)

    except Exception:
        logger.exception("Erreur inattendue du tracker.")

    finally:
        stop_event.set()

        logger.info("Arrêt du tracker...")

        try:
            if discord is not None:
                discord.disconnect()
        finally:
            if not loop.is_closed():
                loop.close()

            asyncio.set_event_loop(None)

            logger.info("Tracker arrêté.")


def main():
    """Démarre le tracker et l'interface de notification."""

    stop_event = Event()

    tray = TrayManager(stop_event=stop_event)

    tracker_thread = Thread(
        target=run_tracker,
        args=(stop_event,),
        name="LoLTracker",
        daemon=False
    )

    def setup_tray(icon):
        icon.visible = True

        # Ferme aussi l'icône si le tracker
        # s'arrête à la suite d'une erreur.
        stop_event.wait()
        icon.stop()

    tracker_thread.start()

    try:
        tray.icon.run(setup=setup_tray)

    except KeyboardInterrupt:
        logger.info("Arrêt demandé depuis le terminal.")

    finally:
        stop_event.set()
        tray.icon.stop()

        tracker_thread.join()

        logger.info("Programme arrêté.")


if __name__ == "__main__":
    main()