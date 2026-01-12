import unittest
from src.core.game import Game
from src.entities.player import Player

class TestGame(unittest.TestCase):

    def test_game_can_be_created(self):
        game = Game()
        self.assertIsNotNone(game)

    def test_game_can_add_player(self):
        game = Game()
        player = Player("Hugo")
        # On suppose que Game a une méthode add_player()
        game.add_player(player)
        self.assertIn(player, game.players)

if __name__ == "__main__":
    unittest.main()