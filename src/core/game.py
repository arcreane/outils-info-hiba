from src.entities.player import Player

class Game:
    def __init__(self):
        self.players = []

    def add_player(self, player: Player):
        self.players.append(player)

    def player_count(self):
        return len(self.players)