from default_config import game_configuer 

class Game:
    """
        Class who Create the whole game obj
    """
    def __init__(self, width: int, height: int) -> None:
        """
            Init the game component:
            (maze view, leaderboard loading, configue parsing ...)
        """
        self.width = width
        self.height = height
        self.configue = game_configuer()
        self.mazeUi = None
        self.leaderBoard = None
        self.namePage = None
        self.Menu = None
        self.state = self.Menu
