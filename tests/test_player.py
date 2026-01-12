import unittest

from src.entities.player import Player


class TestPlayer(unittest.TestCase):
    def test_init_default_health(self):
        p = Player("Hugo")
        self.assertEqual(p.name, "Hugo")
        self.assertEqual(p.health, 100)

    def test_take_damage_reduces_health(self):
        p = Player("Hugo", health=50)
        p.take_damage(10)
        self.assertEqual(p.health, 40)

    def test_take_damage_never_negative(self):
        p = Player("Hugo", health=10)
        p.take_damage(999)
        self.assertEqual(p.health, 0)

    def test_is_alive(self):
        p = Player("Hugo", health=1)
        self.assertTrue(p.is_alive())
        p.take_damage(1)
        self.assertFalse(p.is_alive())


if __name__ == "__main__":
    unittest.main()