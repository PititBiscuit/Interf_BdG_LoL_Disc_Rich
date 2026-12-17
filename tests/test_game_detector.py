
from riot.lobby_manager import LobbyManager
from riot.game_detector import GameDetector


lobby = LobbyManager()
detector = GameDetector(lobby)

try:
    print("\n--- TEST GAME DETECTOR ---")

    result = detector.detect()

    print("\nPhase détectée :", result["phase"])
    print("Statut Discord :", result["status"])
    print("Queue ID :", result["queue_id"])

finally:
    lobby.close()
