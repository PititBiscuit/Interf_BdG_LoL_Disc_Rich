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

import psutil
import requests
import urllib3
import json

urllib3.disable_warnings(
    urllib3.exceptions.InsecureRequestWarning
)

app_port = None
auth_token = None

print("--- RECHERCHE DU CLIENT RIOT ---")

for process in psutil.process_iter(["name", "cmdline"]):
    try:
        name = process.info["name"] or ""

        if name.lower() in (
            "leagueclientux.exe",
            "leagueclient.exe"
        ):
            print(f"Processus détecté : {name}")

            arguments = process.info["cmdline"] or []

            for argument in arguments:
                if argument.startswith("--app-port="):
                    app_port = argument.split("=", 1)[1]

                elif argument.startswith("--remoting-auth-token="):
                    auth_token = argument.split("=", 1)[1]

            if app_port and auth_token:
                print("Paramètres de connexion trouvés !")
                break

    except (psutil.NoSuchProcess, psutil.AccessDenied):
        continue

if not app_port or not auth_token:
    print("\nParamètres LCU introuvables.")
    print("Vérifions les processus et leurs permissions.")
    exit()

print("\nConnexion à la LCU...")

url = f"https://127.0.0.1:{app_port}/lol-lobby/v2/lobby/members"

try:
    response = requests.get(
        url,
        auth=("riot", auth_token),
        verify=False,
        timeout=5
    )

    response.raise_for_status()

    members = response.json()

    print("\n--- IDENTIFICATION DES JOUEURS ---")

    for member in members:
        puuid = member.get("puuid")

        if not puuid:
            continue

        player_url = (
            f"https://127.0.0.1:{app_port}"
            f"/lol-summoner/v2/summoners/puuid/{puuid}"
        )

        try:
            player_response = requests.get(
                player_url,
                auth=("riot", auth_token),
                verify=False,
                timeout=5
            )

            player_response.raise_for_status()
            player_data = player_response.json()

            print("\n--- JOUEUR ---")
            print("Riot ID :", player_data.get("gameName"))
            print("Tagline :", player_data.get("tagLine"))
            print("PUUID correspondant :", player_data.get("puuid"))

        except requests.RequestException as error:
            print("Erreur de récupération du joueur :", error)


except requests.RequestException as error:
    print("Erreur de connexion :", error)
