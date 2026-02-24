import pygame
import settings
from modes import Game, Menu


class App:
    FPS = 10
    MENU = 'menu'
    GAME = 'game'
    RESET = 'reset'
    def _menu(self):
        self.game = None  # reset game session
        self.menu.status = 'menu'
        self.menu.run()
        self.running = self.menu.check_notQUIT
        self.mode = self.menu.status  # change game status

    def _game(self):
        if self.game is None:
            self.game = Game(self.window)  # creation game session
        self.game.run()
        self.running = self.game.check_notQUIT  # check QUIT
        self.mode = self.game.mode  # change game status

    def _reset(self):
        self.game = None  # reset game session
        self.mode = self.GAME

    """main class for creation game"""
    def __init__(self) -> None:
        pygame.init()  # initialization of pygame
        self._dict_menu = {self.MENU: self._menu, self.GAME: self._game, self.RESET: self._reset}
        # window setup
        pygame.display.set_caption("Snake")  # set title
        self.resolution = settings.resolution
        self.window = pygame.display.set_mode(self.resolution)  # creating window
        self.clock = pygame.time.Clock()  # control frame rate
        self.fps = self.FPS   # speed

        # app status
        self.running = True
        self.mode = self.MENU  # current mode of app
        self.menu = Menu(self.window)   # creating menu session
        self.game = None
    def _function_call(self, mode):
        res = self._dict_menu[mode]
        if res:
            res()

    def run(self) -> None:
        """main game loop"""
        while self.running:
            # enter in menu
            self._function_call(self.mode)
            # frame rate
            self.clock.tick(self.fps)


if __name__ == "__main__":
    app = App()
    app.run()
    pygame.quit()
