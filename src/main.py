from src.core.game import Game
from src.entities.player import Player

def main():
    game = Game()

    p1 = Player("Alice", health=30)
    p2 = Player("Bob", health=30)

    game.add_player(p1)
    game.add_player(p2)

    print("Début du duel !")
    print(f"{p1.name} vs {p2.name}\n")

    # 3 tours d'attaque
    for turn in range(1, 4):
        print(f"--- Tour {turn} ---")
        p1.attack(p2, damage=10)
        print(f"{p1.name} attaque {p2.name} -> PV {p2.health}")

        if game.is_game_over():
            break

        p2.attack(p1, damage=10)
        print(f"{p2.name} attaque {p1.name} -> PV {p1.health}")

        if game.is_game_over():
            break

        print()

    alive = game.alive_players()
    if len(alive) == 1:
        print(f"\n✅ Gagnant : {alive[0].name}")
    else:
        print("\n🤝 Match nul (personne n’est tombé à 0).")

if __name__ == "__main__":
    main()