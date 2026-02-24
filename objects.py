import pygame
import random
import settings


class Snake:
    HEAD_RIGHT = pygame.image.load('images/snake_30_head_right.png')
    HEAD_LEFT = pygame.image.load('images/snake_30_head_left.png')
    HEAD_DOWN = pygame.image.load('images/snake_30_head_down.png')
    HEAD_UP = pygame.image.load('images/snake_30_head_up.png')
    BODY_HORI = pygame.image.load('images/snake_30_body_hori.png')
    BODY_VERT = pygame.image.load('images/snake_30_body_vert.png')
    BODY_TURN_UR = pygame.image.load('images/snake_30_body_turn_ur.png')
    BODY_TURN_UL = pygame.image.load('images/snake_30_body_turn_ul.png')
    BODY_TURN_DR = pygame.image.load('images/snake_30_body_turn_dr.png')
    BODY_TURN_DL = pygame.image.load('images/snake_30_body_turn_dl.png')
    TAIL_RIGHT = pygame.image.load('images/snake_30_tail_right.png')
    TAIL_LEFT = pygame.image.load('images/snake_30_tail_left.png')
    TAIL_UP = pygame.image.load('images/snake_30_tail_up.png')
    TAIL_DOWN = pygame.image.load('images/snake_30_tail_down.png')


    """class for creation player"""
    def __init__(self):
        self.object = self.HEAD_RIGHT
        self.body_horizont = self.BODY_HORI
        self.body_vertical = self.BODY_VERT
        self.body_turn_ur = self.BODY_TURN_UR
        self.body_turn_ul = self.BODY_TURN_UL
        self.body_turn_dr = self.BODY_TURN_DR
        self.body_turn_dl = self.BODY_TURN_DL
        self.body_tail_right = self.TAIL_RIGHT
        self.body_tail_left = self.TAIL_LEFT
        self.body_tail_up = self.TAIL_UP
        self.body_tail_down = self.TAIL_DOWN

        # current position of snake on map
        self.x = 30
        self.y = 30
        self.body_type = 'h'
        self.arrow_direction = 'right'

        # size of one part of snake:
        self.width = self.object.get_width()
        self.height = self.object.get_height()

        # creation starting body of snake
        self.length = 10    # start size
        self.coordinate_snake = self.create_starting_snake()    # list of parts of snake

    def create_starting_snake(self):
        coordinate_snake = []
        step = 0
        for i in range(self.length):  # creation an initial snake
            coordinate_snake.append([self.x + step, self.y, self.body_type, self.arrow_direction])
            step += self.x
        self.x *= self.length  # change position of head
        coordinate_snake[0][2] = 'tail_r'
        return coordinate_snake
    #____________________________________________________________________________________________________

    def _condition_coordinate_snake(self, key_direction: list, step):
        dict_key = {
            (step, 0): (self.HEAD_RIGHT, 'up', 'ul', 'down', 'dl', 'h'),   # for right direction
            (-step, 0): (self.HEAD_LEFT, 'up', 'ur', 'down', 'dr', 'h'),   # for left direction
            (0, step): (self.HEAD_DOWN, 'right', 'ur', 'left', 'ul', 'v'), # for down direction
            (0, -step): (self.HEAD_UP, 'right', 'dr', 'left', 'dl', 'v')}  # for up direction
        head, body_1, body_2, body_3, body_4, body_5 = dict_key.get(tuple(key_direction))
        self.object = head
        if self.coordinate_snake[-1][3] == body_1:
            self.body_type = body_2
        elif self.coordinate_snake[-1][3] == body_3:
            self.body_type = body_4
        else:
            self.body_type = body_5

    # ____________________________________________________________________________________________________
    def update(self, direction: list, step: int, arrow_direction: str):
        """update snake data and moving it"""
        self.arrow_direction = arrow_direction
        self._condition_coordinate_snake(direction, step)
        if not self.check_game_over(direction):
            self.x += direction[0]
            self.y += direction[1]
            self.coordinate_snake.append([self.x, self.y, 'head', arrow_direction])
            self.coordinate_snake[-2][-2] = self.body_type
            self.coordinate_snake[-2][-1] = self.arrow_direction
            self.coordinate_snake.pop(0)
            if self.coordinate_snake[0][-1] == 'right':
                self.coordinate_snake[0][-2] = 'tail_r'
            elif self.coordinate_snake[0][-1] == 'left':
                self.coordinate_snake[0][-2] = 'tail_l'
            elif self.coordinate_snake[0][-1] == 'down':
                self.coordinate_snake[0][-2] = 'tail_d'
            elif self.coordinate_snake[0][-1] == 'up':
                self.coordinate_snake[0][-2] = 'tail_u'

    def check_game_over(self, direction) -> bool:
        coordinate = []  # list of coordinate for checking collision
        for i in range(len(self.coordinate_snake)):
            coordinate.append([])
            for j in range(len(self.coordinate_snake[i]) - 2):
                coordinate[i].append(self.coordinate_snake[i][j])

        if (settings.resolution[0] - self.width >= self.x + direction[0] >= 0 and
                settings.resolution[1] - self.height >= self.y + direction[1] >= 0 and
                [self.x + direction[0], self.y + direction[1]] not in coordinate):
            return False
        else:
            return True

    def grow(self):
        """grow of snake"""
        new_part = self.coordinate_snake[0]
        self.coordinate_snake.insert(1, new_part)

    def get_place(self):
        """get current position of head"""
        return self.x, self.y


class Meal:
    """ class for creation meal """
    MEAL = pygame.image.load('images/meal_30.png')
    def __init__(self):
        self.object = self.MEAL

        # size of meal
        self.width = self.object.get_width()
        self.height = self.object.get_height()

        # current position meal on map
        self.x = random.randrange(0, settings.resolution[0] - self.width, self.width)
        self.y = random.randrange(0, settings.resolution[1] - self.height, self.height)

    def respawn(self, coordinate_snake: list):
        """next position on map"""
        coordinate = []  # list of snake coordinate
        for i in range(len(coordinate_snake)):
            coordinate.append([])
            for j in range(len(coordinate_snake[i]) - 2):
                coordinate[i].append(coordinate_snake[i][j])

        self.x = random.randrange(0, settings.resolution[0] - self.width, self.width)
        self.y = random.randrange(0, settings.resolution[1] - self.height, self.height)
        while [self.x, self.y] in coordinate:
            self.x = random.randrange(0, settings.resolution[0] - self.width, self.width)
            self.y = random.randrange(0, settings.resolution[1] - self.height, self.height)

    def get_place(self):
        """get coordinates of position on map"""
        return self.x, self.y


class LevelMenu:
    def __init__(self):
        # fonts
        self.font_name = pygame.font.SysFont('Comic Sans MS', 164, bold=True, italic=True)
        self.font_menu = pygame.font.SysFont('Comic Sans MS', 40, bold=True, italic=True)

        # inscriptions menu level 1
        self.text1_l1 = self.font_menu.render('START GAME', True, pygame.Color('orange'))
        self.text2_l1 = self.font_menu.render('  SETTINGS', True, pygame.Color('orange'))

        # inscriptions menu level 2
        self.text1_l2 = self.font_menu.render('Input settings', True, pygame.Color('orange'))
        self.text2_l2 = self.font_menu.render('Info', True, pygame.Color('orange'))

        # levels
        self.level_menu_1 = [(self.text1_l1, (settings.resolution[0] / 2 - 150, settings.resolution[1] / 2), 0),
                             (self.text2_l1, (settings.resolution[0] / 2 - 150, settings.resolution[1] / 2 + 50), 1)]

        self.level_menu_2 = [(self.text1_l2, (settings.resolution[0] / 2 - 150, settings.resolution[1] / 2), 1),
                             (self.text2_l2, (settings.resolution[0] / 2 - 150, settings.resolution[1] / 2 + 50), 1)]

        # current level
        self.current_level = self.level_menu_1

        self.dict_levels_menu = {1: self.level_menu_1,
                                 2: self.level_menu_2}

    def choice_menu(self, number_menu):
        self.current_level = self.dict_levels_menu[number_menu]

    def check_next_level(self, info: tuple) -> bool:
        return info[2] == 1


    def update_menu(self, array: list):
        if array[0] == self.text2_l1:
            self.current_level = self.level_menu_2


class ContainerInscription:
    def __init__(self, array: dict = None):
        self.inscriptions = array


class Inscription:
    def __init__(self, text: str, color: str) -> None:
        self.font = pygame.font.SysFont('Comic Sans MS', 40, bold=True, italic=True)
        self.inscription = self.font.render(text, True, pygame.Color(color))

        # linked inscription for next level menu
        self.link_inscriptions = []

    def check_link(self) -> bool:
        return len(self.link_inscriptions) != 0

    def add_link(self, inscription: object):
        self.link_inscriptions.append(inscription)
