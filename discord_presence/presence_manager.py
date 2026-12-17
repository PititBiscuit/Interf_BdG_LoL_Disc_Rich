
from pypresence import Presence
import time


class DiscordPresenceManager:

    def __init__(self, application_id):
        self.application_id = application_id
        self.rpc = Presence(application_id)
        self.connected = False

    def connect(self):
        try:
            self.rpc.connect()
            self.connected = True
            print("Connexion à Discord réussie !")
            return True

        except Exception as error:
            print("Impossible de se connecter à Discord :", error)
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
                riot_id = player.get("riot_id", "Inconnu")
                champion_name = player.get("champion", "Inconnu")

                player_kills = player.get("kills", 0)
                player_deaths = player.get("deaths", 0)
                player_assists = player.get("assists", 0)

                premade_text = (
                    f"{riot_id} - {champion_name} - "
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
                large_image=champion.lower(),
                large_text=champion,
                start=start_timestamp
            )

        except Exception as error:
            print("Erreur Rich Presence :", error)

    
    def update_status_presence(self, status):
        """Affiche le statut du client LoL avant le lancement d'une partie."""

        if not self.connected:
            return

        try:
            self.rpc.update(
                details=status[:128],
                state="En attente d'une partie",
                large_image="ashe",
                large_text="League of Legends"
            )

        except Exception as error:
            print("Erreur Rich Presence :", error)

    def disconnect(self):
        if self.connected:
            self.rpc.close()
            self.connected = False
            print("Déconnexion de Discord.")
