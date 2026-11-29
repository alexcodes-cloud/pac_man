from default_config import default_values


class Game:
    """
        Class who Create the whole game obj
    """
    def __init__(self, width: int, height: int) -> None:
        """
            Init the game component:
            (maze view, leaderboard loading, config parsing ...)
        """
        self.width = width
        self.height = height
        self.config = default_values
        self.mazeUi = None
        self.leaderBoard = None
        self.namePage = None
        self.Menu = None
        self.state = self.Menu
