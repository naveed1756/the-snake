print("\t\t\t\t\t\t\tlogs")

# importing required modules

import os

# setting the working directory to the main directory
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(CURRENT_DIR)
os.chdir(ROOT_DIR)


import pygame
import pygame.locals as locals
import events
import renderer
import widgets
import sprites
import scene

import random
from datetime import datetime
from time import sleep
import math

# initialising required modules

pygame.init()
pygame.mixer.init()


# sounds

sfx_score = pygame.mixer.Sound("assets\sfx\score.mp3")
sfx_highscore = pygame.mixer.Sound("assets\sfx\highscore.mp3")
sfx_dead = pygame.mixer.Sound("assets\sfx\dead.mp3")

# pre-works


def initialise_game():
    set_score_board()
    set_time_board()
    set_win_message()
    set_draw_message()
    set_snake()
    set_scene()
    set_scene_renderer()
    set_food()
    global game_started
    game_started = True


# serves as our main window
screen = pygame.display.set_mode(
    (pygame.display.Info().current_w, pygame.display.Info().current_h), pygame.SRCALPHA
)
width, height = screen.get_size()

snake = None
snake2 = None
game_scene = None
scene_renderer = None
game_bounds = [20, 20, width - 40, height - 40]
score_board = None
score_board2 = None
win_message = None
draw_message = None
score = 0
score2 = 0
time_board = None
start_time = None
total_time = 120
time_left = 120

# constants
freeze_probability = 10
speed_probability = 10
invisibility_probability = 10
extra_point_probability = 10


def set_snake():
    global snake
    snake = sprites.Snake()
    snake.head_pos = [width / 2, height / 2]
    snake.bounds = game_bounds
    snake.speed = 20
    snake.generate_body()

    snake.control_type = "key"
    snake.controls["move_up"] = 1073741906
    snake.controls["move_down"] = 1073741905
    snake.controls["move_left"] = 1073741904
    snake.controls["move_right"] = 1073741903
    snake.init_controls()

    print("snake 1 initialised")

    global snake2
    snake2 = sprites.Snake()
    snake2.fill_colour = (255, 0, 0)
    snake2.head_pos = [width / 2, height / 2]
    snake2.stroke_colour = snake2.fill_colour
    snake2.bounds = game_bounds
    snake2.speed = 20
    snake2.generate_body()
    snake2.init_controls()

    print("snake 2 initialised")


def set_scene():
    global game_scene
    game_scene = scene.Scene(game_bounds[2], game_bounds[3], 10, 50)
    game_scene.offset = [game_bounds[0], game_bounds[1]]
    game_scene.stroke_colour = (255, 255, 255)
    game_scene.sprites.append(snake)
    game_scene.sprites.append(snake2)
    game_scene.sprites.append(score_board)
    game_scene.sprites.append(score_board2)
    game_scene.sprites.append(time_board)
    game_scene.sprites.append(win_message)
    game_scene.sprites.append(draw_message)

    print("scene initialised")


def set_scene_renderer():
    global scene_renderer
    scene_renderer = renderer.SceneRenderer(screen, game_scene)


def set_food():
    food = sprites.Food(snake, snake2)
    food.pos = [
        random.randint(
            game_bounds[0] + food.width,
            game_bounds[0] + game_bounds[2] - 2 * food.width,
        ),
        random.randint(
            game_bounds[1] + food.width,
            game_bounds[1] + game_bounds[3] - 2 * food.width,
        ),
    ]
    chance = random.randint(1, 100)
    if chance <= freeze_probability:
        food.effect = "freeze"
        food.fill_colour = (100, 200, 200)
        food.stroke_colour = (100, 200, 200)
    else:
        chance = random.randint(1, 100)
        if chance <= speed_probability:
            food.effect = "fast"
            food.fill_colour = (250, 200, 50)
            food.stroke_colour = (250, 200, 50)
        else:
            chance = random.randint(1, 100)
            if chance <= invisibility_probability:
                food.effect = "invisible"
                food.fill_colour = (250, 0, 250)
                food.stroke_colour = (250, 0, 250)
            else:
                chance = random.randint(1, 100)
                if chance <= extra_point_probability:
                    food.effect = "extrapoint"
                    food.point = 300
                    food.fill_colour = (103, 0, 67)
                    food.stroke_colour = (103, 0, 67)

    def on_consumed():
        sfx_score.play()
        global score
        snake.extend_body()
        score += food.point
        update_score_board()
        try:
            game_scene.sprites.remove(food)
            set_food()
        except:
            pass

        if food.effect == "freeze":
            snake2.frozen = True
        elif food.effect == "fast":
            snake.fast = True
        elif food.effect == "invisible":
            snake2.invisible = True

    def on_consumed2():
        sfx_score.play()
        global score2
        snake2.extend_body()
        score2 += food.point
        update_score_board2()
        try:
            game_scene.sprites.remove(food)
            set_food()
        except:
            pass

        if food.effect == "freeze":
            snake.frozen = True
        elif food.effect == "fast":
            snake2.fast = True
        elif food.effect == "invisible":
            snake.invisible = True

    food.on_consumed = on_consumed
    food.on_consumed2 = on_consumed2
    game_scene.sprites.append(food)


def set_score_board():
    global score_board
    score_board = widgets.Button(
        "SCORE 1 : 0", (100, 30), ".\\assets\\fonts\\RishgularTry-x30DO.ttf"
    )
    score_board.font_size = 30
    score_board.text_colour = (25, 100, 25)
    score_board.set_custom_font()
    score_board.autofit_size()
    rect = score_board.get_rect()
    score_board.pos_x -= rect.left
    score_board.pos_y -= rect.top
    game_bounds[1] = rect.height
    game_bounds[3] = height - 2 * rect.height

    global score_board2
    score_board2 = widgets.Button(
        "SCORE 2 : 0", (100, 30), ".\\assets\\fonts\\RishgularTry-x30DO.ttf"
    )
    score_board2.font_size = 30
    score_board2.text_colour = (255, 0, 0)
    score_board2.set_custom_font()
    score_board2.autofit_size()
    rect = score_board2.get_rect()
    score_board2.pos_x -= rect.left - score_board.get_rect().width - 50
    score_board2.pos_y -= rect.top


def set_time_board():
    global time_board
    global start_time
    time_board = widgets.Button(
        "TIME LEFT : 300", (100, 30), ".\\assets\\fonts\\RishgularTry-x30DO.ttf"
    )
    time_board.font_size = 30
    time_board.text_colour = (170, 170, 170)
    time_board.set_custom_font()
    time_board.autofit_size()
    rect = time_board.get_rect()
    time_board.pos_x = width - rect.width
    time_board.pos_y -= rect.top
    start_time = datetime.now()
    time_board.update = update_time_board


def set_win_message():
    global win_message
    win_message = widgets.Button(
        "", (100, 30), ".\\assets\\fonts\\RishgularTry-x30DO.ttf"
    )
    win_message.font_size = 50
    win_message.text_colour = (190, 0, 0)
    win_message.set_custom_font()
    win_message.autofit_size()
    win_message.pos_x = game_bounds[2] / 2 + game_bounds[0]
    win_message.pos_y = game_bounds[3] / 2 + game_bounds[1]
    win_message.display = False


def set_draw_message():
    global draw_message
    draw_message = widgets.Button(
        "", (100, 30), ".\\assets\\fonts\\RishgularTry-x30DO.ttf"
    )
    draw_message.text = "THE GAME IS A TIE"
    draw_message.font_size = 50
    draw_message.text_colour = (190, 0, 0)
    draw_message.set_custom_font()
    draw_message.autofit_size()
    draw_message.pos_x = game_bounds[2] / 2 + game_bounds[0]
    draw_message.pos_y = game_bounds[3] / 2 + game_bounds[1]
    draw_message.display = False


def update_win_message(number):
    win_message.text = "PLAYER {0} IS THE WINNER".format(number)
    win_message.font_size = 50
    win_message.text_colour = (190, 0, 0)
    win_message.set_custom_font()
    win_message.autofit_size()


def update_time_board():
    global time_left
    current_time = datetime.now()
    time_elapsed = current_time - start_time
    time_left = total_time - math.trunc(time_elapsed.total_seconds())
    if time_left == -1:
        global time_up
        if score2 > score:
            update_win_message(2)
            win_message.display = True
        elif score > score2:
            update_win_message(1)
            win_message.display = True
        else:
            draw_message.display = True
        time_up = True
        sfx_highscore.play()
        return
    time_board.text = "TIME LEFT : " + str(time_left)
    time_board.set_custom_font()
    time_board.autofit_size()


def update_score_board():
    score_board.text = "SCORE 1 : " + str(score)
    score_board.set_custom_font()
    score_board.autofit_size()
    rect = score_board.get_rect()
    score_board.pos_x -= rect.left


def update_score_board2():
    score_board2.text = "SCORE 2 : " + str(score2)
    score_board2.set_custom_font()
    score_board2.autofit_size()
    rect = score_board2.get_rect()
    score_board2.pos_x -= rect.left - score_board.get_rect().width - 50


game_started = False
initialise_game()


def game_loop():
    game_scene.update()
    scene_renderer.render()
    # if snake.motion_direction == "L":
    #    pygame.draw.circle(screen, (255, 0, 0), snake.squares[0].topright, 3)
    # if snake.motion_direction == "R":
    #    pygame.draw.circle(screen, (255, 0, 0), snake.squares[0].topleft, 3)
    # if snake.motion_direction == "U":
    #    pygame.draw.circle(screen, (255, 0, 0), snake.squares[0].bottomleft, 3)
    # if snake.motion_direction == "D":
    #    pygame.draw.circle(screen, (255, 0, 0), snake.squares[0].topright, 3)


# infinite while loop to prevent the program ending in an instant. this loops runs forever until the user clicks the close button
game_on = True
time_up = False
while game_on:
    pygame.time.delay(10)
    captured_events = pygame.event.get()

    for event in captured_events:
        # calling the required function if event handler is assigned to the particular event
        if event.type in events.event_handlers:
            events.event_handlers[event.type](event)

        # to stop the infinite loop when the user clicks on the close button
        if event.type == locals.QUIT:
            game_on = False

    game_loop()
    pygame.display.update()
    if time_up:
        print("game closing")
        sleep(8)
        exit(1)
        game_on = False
