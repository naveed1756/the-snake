# importing required modules

import pygame
import pygame.locals as locals
import physics


# initialising pygame
pygame.init()


# event handlers for handling events already defined in the pygame module
event_elements = {
    locals.MOUSEMOTION: [],
    locals.MOUSEBUTTONDOWN: [],
    locals.KEYDOWN: [],
}

event_sprites = {locals.KEYDOWN: []}


# event handlers for custom created events
custom_event_elements = {"MOUSEOUT": [], "MOUSEIN": [], "FOCUSOUT": [], "FOCUSIN": []}

custom_event_sprites = {}


# variables required for detecting custom events
mouse_entered_elements = []
focused_elements = []


# function to check if an element has a event handler
def does_element_contain_handler(element, event_type):
    if event_type in element.event_handlers:
        return True
    else:
        return False


# method to handle quit event that occurs when user closes the window
def on_quit(event):
    print("game is closing")
    exit(0)


# method to handle mousemotion event that occurs when user moves the mouse
def on_move(event):
    for element in event_elements[locals.MOUSEMOTION]:
        if physics.is_point_on_element(element, event.pos):
            if does_element_contain_handler(element, locals.MOUSEMOTION):
                if element.display:
                    element.event_handlers[locals.MOUSEMOTION](element, event)

    for element in custom_event_elements["MOUSEIN"]:
        if element not in mouse_entered_elements:
            if physics.is_point_on_element(element, event.pos):
                mouse_entered_elements.append(element)
                if does_element_contain_handler(element, "MOUSEIN"):
                    if element.display:
                        element.event_handlers["MOUSEIN"](element, event)

    for element in custom_event_elements["MOUSEOUT"]:
        if element in mouse_entered_elements:
            if not physics.is_point_on_element(element, event.pos):
                mouse_entered_elements.remove(element)
                if does_element_contain_handler(element, "MOUSEOUT"):
                    if element.display:
                        element.event_handlers["MOUSEOUT"](element, event)


# method to handle mousedown event that occurs when user presses the mouse button
def on_mouse_down(event):
    for element in event_elements[locals.MOUSEBUTTONDOWN]:
        if physics.is_point_on_element(element, event.pos):
            if does_element_contain_handler(element, locals.MOUSEBUTTONDOWN):
                if element.display:
                    element.event_handlers[locals.MOUSEBUTTONDOWN](element, event)

    for element in custom_event_elements["FOCUSOUT"]:
        if element in focused_elements:
            if not physics.is_point_on_element(element, event.pos):
                focused_elements.remove(element)
                if does_element_contain_handler(element, "FOCUSOUT"):
                    if element.display:
                        element.event_handlers["FOCUSOUT"](element, event)

    for element in custom_event_elements["FOCUSIN"]:
        if element not in focused_elements:
            if physics.is_point_on_element(element, event.pos):
                focused_elements.append(element)
                if does_element_contain_handler(element, "FOCUSIN"):
                    if element.display:
                        element.event_handlers["FOCUSIN"](element, event)


# method to handle keydown event that occurs when the user presses a key
def on_key_down(event):
    for element in event_elements[locals.KEYDOWN]:
        if does_element_contain_handler(element, locals.KEYDOWN):
            element.event_handlers[locals.KEYDOWN](element, event)

    for sprite in event_sprites[locals.KEYDOWN]:
        if does_element_contain_handler(sprite, locals.KEYDOWN):
            sprite.event_handlers[locals.KEYDOWN](sprite, event)


# grouping all the event handlers in a dictionary
event_handlers = {
    locals.QUIT: on_quit,
    locals.MOUSEMOTION: on_move,
    locals.MOUSEBUTTONDOWN: on_mouse_down,
    locals.KEYDOWN: on_key_down,
}
