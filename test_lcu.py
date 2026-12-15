
import psutil
import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

app_port = None
auth_token = None

# Recherche du processus LeagueClient.exe
for process in psutil.process_iter(["name", "cmdline"]):
    try:
        if process.info["name"] == "LeagueClient.exe":
            arguments = process.info["cmdline"] or []

            for argument in arguments:
                if argument.startswith("--app-port="):
                    app_port = argument.split("=", 1)[1]

                elif argument.startswith("--remoting-auth-token="):
                    auth_token = argument.split("=", 1)[1]

            if app_port and auth_token:
                break

    except (psutil.NoSuchProcess, psutil.AccessDenied):
        continue

if not app_port or not auth_token:
    print("Impossible de trouver les informations de connexion LCU.")
    print("Vérifie que le client League of Legends est ouvert.")
    exit()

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

    print("\n--- MEMBRES DU LOBBY ---")

    for member in members:
        print(
            "Joueur :", member.get("summonerName"),
            "| PUUID :", member.get("puuid"),
            "| Position :", member.get("firstPositionPreference")
        )

    print("\nNombre de membres :", len(members))

except requests.RequestException as error:
    print("Erreur de connexion à la LCU :", error)
