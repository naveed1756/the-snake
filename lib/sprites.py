import pygame
import pygame.locals as locals
import events
import copy
import physics


# constants
max_freeze_count = 100
colour_after_freeze = (200, 200, 200)

max_fast_count = 100
fast_speed_increase = 30

max_invisible_count = 300


class Snake:
    def __init__(self):
        self.size = 4
        self.width = 20
        self.fill_colour = (25, 100, 25)
        self.stroke_colour = self.fill_colour
        self.squares = []

        self.head_pos = [0, 0]
        self.display = True

        self.controls = {
            "move_up": "W",
            "move_down": "S",
            "move_left": "A",
            "move_right": "D",
        }
        self.control_type = "alp"

        self.motion_direction = "L"
        self.speed = 1
        self.event_handlers = {}

        self.bounds = None
        self.on_snake_hit_bounds = None

        self.self_eater = True
        self.on_snake_self_ate = None

        self.frozen = False
        self.frozen_counter = 0
        self.fill_colour_before_freeze = self.fill_colour
        self.stroke_colour_before_freeze = self.stroke_colour

        self.fast = False
        self.fast_counter = 0

        self.invisible = False
        self.invisible_counter = 0

    def init_controls(self):
        events.event_sprites[locals.KEYDOWN].append(self)

        # event.key
        def on_key_down(self, event):
            if self.frozen:
                return
            if self.control_type == "alp":
                if event.unicode.lower() == self.controls["move_up"].lower():
                    self.motion_direction = "U"
                elif event.unicode.lower() == self.controls["move_down"].lower():
                    self.motion_direction = "D"
                elif event.unicode.lower() == self.controls["move_left"].lower():
                    self.motion_direction = "L"
                elif event.unicode.lower() == self.controls["move_right"].lower():
                    self.motion_direction = "R"
            elif self.control_type == "key":
                if event.key == self.controls["move_up"]:
                    self.motion_direction = "U"
                elif event.key == self.controls["move_down"]:
                    self.motion_direction = "D"
                elif event.key == self.controls["move_left"]:
                    self.motion_direction = "L"
                elif event.key == self.controls["move_right"]:
                    self.motion_direction = "R"

        self.event_handlers[locals.KEYDOWN] = on_key_down

    def update(self):
        if self.frozen:
            self.fill_colour = copy.deepcopy(colour_after_freeze)
            self.stroke_colour = copy.deepcopy(colour_after_freeze)
            self.frozen_counter += 1
            if self.frozen_counter >= max_freeze_count:
                self.frozen = False
                self.frozen_counter = 0
                self.fill_colour = copy.deepcopy(self.fill_colour_before_freeze)
                self.stroke_colour = copy.deepcopy(self.stroke_colour_before_freeze)
            return
        self.fill_colour_before_freeze = copy.deepcopy(self.fill_colour)
        self.stroke_colour_before_freeze = copy.deepcopy(self.stroke_colour)
        if self.fast:
            self.speed = fast_speed_increase
            self.fast_counter += 1
            if self.fast_counter >= max_fast_count:
                self.fast = False
                self.fast_counter = 0
                self.speed = 20
        if self.bounds:
            if physics.check_snake_touches_border(self, self.bounds):
                if self.on_snake_hit_bounds:
                    self.on_snake_hit_bounds(1)
                return
        if not self.self_eater:
            if physics.check_snake_self_collision(self):
                if self.on_snake_self_ate:
                    self.on_snake_self_ate(2)
                return
        if self.motion_direction == "U":
            self.move_up(self.speed)
        elif self.motion_direction == "D":
            self.move_down(self.speed)
        elif self.motion_direction == "L":
            self.move_left(self.speed)
        elif self.motion_direction == "R":
            self.move_right(self.speed)

    def generate_body(self):
        head_square = pygame.rect.Rect(
            self.head_pos[0], self.head_pos[1], self.width, self.width
        )
        self.squares.append(head_square)
        for index in range(self.size):
            prev_square = self.squares[index]
            square = pygame.rect.Rect(
                prev_square.left + self.width, prev_square.top, self.width, self.width
            )
            self.squares.append(square)

    def extend_body(self):
        tail_square = self.squares[-1]
        tail_prev_square = self.squares[-2]
        new_tail_square = None
        if tail_square.left > tail_prev_square.left:
            new_tail_square = pygame.rect.Rect(
                tail_square.left + self.width, tail_square.top, self.width, self.width
            )
        elif tail_square.left < tail_prev_square.left:
            new_tail_square = pygame.rect.Rect(
                tail_square.left - self.width, tail_square.top, self.width, self.width
            )
        elif tail_square.top > tail_prev_square.top:
            new_tail_square = pygame.rect.Rect(
                tail_square.left, tail_square.top + self.width, self.width, self.width
            )
        elif tail_square.top < tail_prev_square.top:
            new_tail_square = pygame.rect.Rect(
                tail_square.left, tail_square.top - self.width, self.width, self.width
            )
        self.squares.append(new_tail_square)
        self.size += 1

    def move_up(self, displacement):
        head_square = self.squares[0]
        prev_square_pos = [head_square.left, head_square.top]
        head_square.top -= displacement
        self.head_pos[1] -= displacement
        for index in range(1, self.size + 1):
            this_square = self.squares[index]
            new_square_pos = [prev_square_pos[0], prev_square_pos[1]]
            prev_square_pos = [this_square.left, this_square.top]
            this_square.left = new_square_pos[0]
            this_square.top = new_square_pos[1]

    def move_down(self, displacement):
        head_square = self.squares[0]
        prev_square_pos = [head_square.left, head_square.top]
        head_square.top += displacement
        self.head_pos[1] += displacement
        for index in range(1, self.size + 1):
            this_square = self.squares[index]
            new_square_pos = [prev_square_pos[0], prev_square_pos[1]]
            prev_square_pos = [this_square.left, this_square.top]
            this_square.left = new_square_pos[0]
            this_square.top = new_square_pos[1]

    def move_left(self, displacement):
        head_square = self.squares[0]
        prev_square_pos = [head_square.left, head_square.top]
        head_square.left -= displacement
        self.head_pos[0] -= displacement
        for index in range(1, self.size + 1):
            this_square = self.squares[index]
            new_square_pos = [prev_square_pos[0], prev_square_pos[1]]
            prev_square_pos = [this_square.left, this_square.top]
            this_square.left = new_square_pos[0]
            this_square.top = new_square_pos[1]

    def move_right(self, displacement):
        head_square = self.squares[0]
        prev_square_pos = [head_square.left, head_square.top]
        head_square.left += displacement
        self.head_pos[0] += displacement
        for index in range(1, self.size + 1):
            this_square = self.squares[index]
            new_square_pos = [prev_square_pos[0], prev_square_pos[1]]
            prev_square_pos = [this_square.left, this_square.top]
            this_square.left = new_square_pos[0]
            this_square.top = new_square_pos[1]

    def render(self, destination):
        if self.invisible:
            self.invisible_counter += 1
            if self.invisible_counter >= max_invisible_count:
                self.invisible = False
                self.invisible_counter = 0
            return
        for square in self.squares:
            square_surface = pygame.surface.Surface(square.size, pygame.SRCALPHA)
            pygame.draw.rect(
                square_surface, self.fill_colour, (0, 0, self.width, self.width), 0
            )
            pygame.draw.rect(
                square_surface, self.stroke_colour, (0, 0, self.width, self.width), 1
            )
            destination.blit(square_surface, square)


class Food:
    def __init__(self, hunter, hunter2):
        self.width = 20
        self.fill_colour = (0, 0, 190)
        self.stroke_colour = self.fill_colour
        self.pos = [0, 0]
        self.display = True
        self.hunter = hunter
        self.hunter2 = hunter2

        self.on_consumed = None
        self.on_consumed2 = None
        self.effect = None
        self.point = 100

    def get_rect(self):
        rect = pygame.rect.Rect(self.pos[0], self.pos[1], self.width, self.width)
        return rect

    def update(self):
        head_square = self.hunter.squares[0]
        head_square2 = self.hunter2.squares[0]
        food_square = self.get_rect()
        if food_square.colliderect(head_square):
            if self.on_consumed:
                self.on_consumed()
        if food_square.colliderect(head_square2):
            if self.on_consumed2:
                self.on_consumed2()

    def render(self, destination):
        food_surface = pygame.surface.Surface((self.width, self.width), pygame.SRCALPHA)
        pygame.draw.rect(
            food_surface, self.fill_colour, (0, 0, self.width, self.width), 0
        )
        pygame.draw.rect(
            food_surface, self.stroke_colour, (0, 0, self.width, self.width), 1
        )
        destination.blit(food_surface, self.get_rect())
