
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

    def update_presence(self, champion, kills, deaths, assists, game_time):

        if not self.connected:
            return

        minutes = int(game_time // 60)
        seconds = int(game_time % 60)

        try:
            self.rpc.update(
                details=f"Joue {champion}",
                state=f"{kills}/{deaths}/{assists} | {minutes:02d}:{seconds:02d}",
                large_image=champion.lower(),
                large_text=champion,
                start=int(time.time() - game_time)
            )

        except Exception as error:
            print("Erreur Rich Presence :", error)

    def disconnect(self):
        if self.connected:
            self.rpc.close()
            self.connected = False
            print("Déconnexion de Discord.")
