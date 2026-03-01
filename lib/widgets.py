
#importing required modules

import pygame
import pygame.locals as locals
import events

#initialising pygame

main_screen = None
background = None


#function to initialise this module
def init(options):

    global main_screen, background
    main_screen = options["main_screen"]

    #code to define the background
    background = pygame.Surface((options["background_width"], options["background_height"]))



#parent class for all widgets
class Widget:

    def __init__(self, text, size, style):
        
        self.name = "Widget"
        self.pos_x = 0
        self.pos_y = 0

        self.fill_colour = (0, 0, 0, 0)
        self.stroke_colour = (0, 0, 0, 0)
        self.text_colour = (0, 0, 0, 0)

        self.padding_x = 10
        self.padding_y = 10
        self.border_radius = 0
        self.border_width = 2

        self.event_handlers = {}
        self.display = True

        self.width = size[0]
        self.height = size[1]

        self.element_surface = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        self.font_size = 10
        self.font_style = style
        self.font = pygame.font.SysFont(self.font_style, self.font_size)
        self.text = text
        self.text_surface = self.font.render(text, False, self.text_colour)

    
    def get_rect(self):
        rect = self.element_surface.get_rect()
        rect.center = (self.pos_x, self.pos_y)
        return rect
    
    def autofit_size(self):
        text_surface_size = self.text_surface.get_size()
        self.width = text_surface_size[0] + 2 * self.padding_x
        self.height = text_surface_size[1] + 2 * self.padding_y
        self.element_surface = pygame.transform.scale(self.element_surface, (self.width, self.height))


    def set_font(self):
        self.font = pygame.font.SysFont(self.font_style, self.font_size)
        self.text_surface = self.font.render(self.text, True, self.text_colour)

    def set_custom_font(self):
        self.font = pygame.font.Font(self.font_style, self.font_size)
        self.text_surface = self.font.render(self.text, True, self.text_colour)
        
    def add_event_handler(self, event_type, callback):
        self.event_handlers[event_type] = callback
        events.event_elements[event_type].append(self)
    
    def add_custom_event_handler(self, event_type, callback):
        self.event_handlers[event_type] = callback
        events.custom_event_elements[event_type].append(self)

    def update(self):
        return

    def render(self, destination):
        return


#class that holds blueprint for a button
class Button(Widget):

    def __init__(self, text, size, style):
        
        Widget.__init__(self, text, size, style)
        self.name = "Butoon"


    def render(self, destination):
        button_rect = self.get_rect()
        text_rect = self.text_surface.get_rect()
        text_rect.center = (self.pos_x, self.pos_y)
        pygame.draw.rect(self.element_surface, self.fill_colour, self.element_surface.get_rect(), 0, self.border_radius)
        pygame.draw.rect(self.element_surface, self.stroke_colour, self.element_surface.get_rect(), self.border_width, self.border_radius)
        destination.blit(self.element_surface, button_rect)
        destination.blit(self.text_surface, text_rect)




#class that holds blueprint for an input field
class InputField(Widget):
    
    

    def __init__(self, size, style, max_input_length):
        Widget.__init__(self, "", size, style)

        self.name = "input field"
        self.focused = False
        self.custom_font = False
        self.on_focus_in = None
        self.on_key_down = None
        self.on_change = None
        self.max_input_length = max_input_length

        def on_focus_in(self, event):
            self.focused = True
            if self.on_focus_in:
                self.on_focus_in(self, event)

        def on_key_press(self, event):
            if not self.focused:
                return
            if event.key == locals.K_RETURN:
                self.focused = False
                if self.on_change:
                    self.on_change(self, event)
            elif event.key == locals.K_BACKSPACE:
                self.text = self.text[:-1]
            else:
                if len(self.text) != self.max_input_length:
                    self.text += event.unicode
            if self.custom_font:
                self.set_custom_font()
            else:
                self.set_font()

            
            if self.on_key_down:
                self.on_key_down(self, event)

        def on_focus_out(self, event):
            self.focused = False
            if self.on_change:
                self.on_change(self, event)


        self.add_custom_event_handler("FOCUSIN", on_focus_in)
        self.add_event_handler(locals.KEYDOWN, on_key_press)
        self.add_custom_event_handler("FOCUSOUT", on_focus_out)
    
    def autofit_size(self):
        text_surface_size = self.text_surface.get_size()
        self.width = text_surface_size[0] + 2 * self.padding_x
        self.element_surface = pygame.transform.scale(self.element_surface, (self.width, self.height))

    def render(self, destination):
        text_rect = self.text_surface.get_rect()
        text_rect.center = (self.pos_x, self.pos_y)
        input_rect = self.get_rect()
        if text_rect.width + 2 * self.padding_x > input_rect.width:
            self.autofit_size()
        pygame.draw.rect(destination, self.fill_colour, input_rect, 0, self.border_radius)
        pygame.draw.rect(destination, self.stroke_colour, input_rect, self.border_width, self.border_radius)
        destination.blit(self.text_surface, text_rect)



#class that is used to pack other widgets together
class Frame(Widget):

    def __init__(self, size, packing = "POSITIONAL"):
        Widget.__init__(self, "", size, None)

        self.widgets = [[]]
        self.packing = packing

        if packing == "POSITIONAL":
            pass
        elif packing == "GRIDDED":
            self.spacing = 0

    
    def autofit_size(self):
        total_width = 0
        total_height = 0
        column_max_width = 0
        occupied_height = 0
        max_widget_count = 0

        for row in self.widgets:
            column_max_height = 0
            occupied_width = 0
            widget_count = 0

            for widget in row:
                occupied_width += widget.width
                column_max_height = max(widget.height, column_max_height)
                widget_count += 1

            column_max_width = max(occupied_width, column_max_width)
            max_widget_count = max(widget_count, max_widget_count)
            occupied_height += column_max_height
            
        total_height = occupied_height + 2 * self.padding_y + len(self.widgets) * self.spacing
        total_width = column_max_width + 2 * self.padding_x + max_widget_count * self.spacing
        self.element_surface = pygame.transform.scale(self.element_surface, (total_width, total_height))
        return (total_width, total_height)
        



    def render(self, destination):
        self.element_surface.fill((0, 0, 0, 0))
        if self.packing == "POSITIONAL":
            pygame.draw.rect(destination, self.fill_colour, frame_rect, 0, self.border_radius)
            for widget in self.widgets:
                if widget.display:
                    widget.render(destination)
            frame_rect = self.get_rect()
            pygame.draw.rect(destination, self.stroke_colour, frame_rect, self.border_width, self.border_radius)
            return

        row_number = 0
        occupied_height = 0
        for row in self.widgets:
            column_number = 0
            occupied_width = 0
            column_max_height = 0
            for widget in row:
                x = self.padding_x + column_number * self.spacing + occupied_width
                y = self.padding_y + row_number * self.spacing + occupied_height
                widget.pos_x = x + widget.width / 2
                widget.pos_y = y + widget.height / 2
                
                if widget.display:
                    widget.render(self.element_surface)

                widget.pos_x += self.pos_x - self.width / 2
                widget.pos_y += self.pos_y - self.height / 2

                occupied_width += widget.width
                column_max_height = max(widget.height, column_max_height)
                column_number += 1

            occupied_height += column_max_height
            row_number += 1

        width, height = self.autofit_size()
        self.width = width
        self.height = height
        frame_rect = self.get_rect()
        pygame.draw.rect(destination, self.fill_colour, frame_rect, 0, self.border_radius)
        destination.blit(self.element_surface, frame_rect)
        pygame.draw.rect(destination, self.stroke_colour, frame_rect, self.border_width, self.border_radius)
        