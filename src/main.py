from src.core.game import Game
from src.entities.player import Player

def main():
    game = Game()
    player = Player("Hugo")
    game.add_player(player)
    game.run()

if __name__ == "__main__":
    main()