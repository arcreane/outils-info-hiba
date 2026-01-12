import unittest
from src.entities.player import Player

class TestPlayer(unittest.TestCase):

    def test_player_initial_health(self):
        player = Player("Hugo")
        self.assertEqual(player.health, 100)

    def test_player_take_damage(self):
        player = Player("Hugo")
        player.take_damage(30)
        self.assertEqual(player.health, 70)

    def test_player_cannot_have_negative_health(self):
        player = Player("Hugo")
        player.take_damage(200)
        self.assertEqual(player.health, 0)

    def test_player_is_alive(self):
        player = Player("Hugo")
        self.assertTrue(player.is_alive())
        player.take_damage(200)
        self.assertFalse(player.is_alive())

if __name__ == "__main__":
    unittest.main()