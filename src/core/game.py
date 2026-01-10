class Game:
    """
    Classe principale du jeu.
    Elle gère le cycle de vie du jeu (initialisation, lancement, arrêt).
    """

    def __init__(self):
        self.is_running = False

    def start(self):
        """Démarre le jeu"""
        self.is_running = True
        print("Le jeu démarre")

    def stop(self):
        """Arrête le jeu"""
        self.is_running = False
        print("Le jeu s'arrête")