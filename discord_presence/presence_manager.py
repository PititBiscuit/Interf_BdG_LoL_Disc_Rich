
from pypresence import Presence
import time
from core.logger import logger


class DiscordPresenceManager:

    def __init__(self, application_id):
        self.application_id = application_id
        self.rpc = Presence(application_id)
        self.connected = False

    def connect(self):
        try:
            self.rpc.connect()
            self.connected = True
            logger.info("Connexion à Discord réussie !")
            return True

        except Exception as error:
            logger.exception("Impossible de se connecter à Discord :")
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
                large_image=champion.lower(),
                large_text=champion,
                start=start_timestamp
            )

        except Exception as error:
            logger.exception("Erreur Rich Presence :")

    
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
            logger.exception("Erreur Rich Presence :")

    def disconnect(self):
        if self.connected:
            self.rpc.close()
            self.connected = False
            logger.info("Déconnexion de Discord.")
