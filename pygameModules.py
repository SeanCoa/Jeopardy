import pygame

pygame.init()
pygame.font.init()

# For all files using these modules: "import pygameModules as pym" at top of file
# **This file must be in same folder as file utilizing modules**

# Colors
colors = {  # Ex: pym.colors["black"]
    "black": (0, 0, 0),          "Black": (0, 0, 0),
    "silver": (192, 192, 192),   "Silver": (192, 192, 192),
    "gray": (128, 128, 128),     "Gray": (128, 128, 128),
    "white": (255, 255, 255),    "White": (255, 255, 255),
    "maroon": (128, 0, 0),       "Maroon": (128, 0, 0),
    "red": (255, 0, 0),          "Red": (255, 0, 0),
    "purple": (128, 0, 128),     "Purple": (128, 0, 128),
    "green": (0, 128, 0),        "Green": (0, 128, 0),
    "lime": (0, 255, 0),         "Lime": (0, 255, 0),
    "olive": (128, 128, 0),      "Olive": (128, 128, 0),
    "yellow": (255, 255, 0),     "Yellow": (255, 255, 0),
    "navy": (0, 0, 128),         "Navy": (0, 0, 128),
    "blue": (0, 0, 255),         "Blue": (0, 0, 255),
    "teal": (0, 128, 128),       "Teal": (0, 128, 128),
    "aqua": (0, 255, 255),       "Aqua": (0, 255, 255),

}


# Create buttons and detect when clicked
class Button:  # NOTE: Location is centerpoint
    def __init__(self, x, y, idle_image, active_image, scale, rotation, custom_scale=()):  # Ex: myButton = pym.Button(50, 75, button_img, 0.8, 0)
        width, height = idle_image.get_width(), idle_image.get_height()
        if custom_scale:
            self.idle_image = pygame.transform.scale(idle_image, custom_scale)
            self.active_image = pygame.transform.scale(active_image, custom_scale)
        else:
            self.idle_image = pygame.transform.scale(idle_image, (int(width * scale), int(height * scale)))
            self.active_image = pygame.transform.scale(active_image, (int(width * scale), int(height * scale)))
        self.idle_image = pygame.transform.rotate(self.idle_image, rotation)
        self.active_image = pygame.transform.rotate(self.active_image, rotation)
        self.idle_button = self.idle_image
        self.active_button = self.active_image
        self.rect = self.idle_image.get_rect()
        self.rect.center = (x, y)
        self.clicked = False

    def draw(self, surface):  # Ex: myButton.draw(screen)
        action = False
        pos = pygame.mouse.get_pos()

        if self.rect.collidepoint(pos):
            self.image = self.active_button
            if pygame.mouse.get_pressed()[0] == 1 and self.clicked is False:
                self.clicked = True
                action = True
        if pygame.mouse.get_pressed()[0] == 0:
            self.clicked = False
        if not self.rect.collidepoint(pos):
            self.image = self.idle_button

        surface.blit(self.image, (self.rect.x, self.rect.y))
        return action


# Write text on screen
def display_text(surface, text, location, color,  # NOTE: Location is TOPLEFT
                 font, size):  # Ex: pym.display_text(screen, "Hello World", (50, 75), (0, 0, 0), 50)
    display_font = pygame.font.Font(font, int(size))
    display_words = display_font.render(str(text), True, color)
    display_rect = display_words.get_rect()
    display_rect.topleft = location
    surface.blit(display_words, display_rect)

def display_text_center(surface, text, location, color,  # NOTE: Location is centerpoint
                 font, size):  # Ex: pym.display_text(screen, "Hello World", (50, 75), (0, 0, 0), 50)
    display_font = pygame.font.Font(font, int(size))
    display_words = display_font.render(str(text), True, color)
    display_rect = display_words.get_rect()
    display_rect.center = location
    surface.blit(display_words, display_rect)


# Display image on screen
def display_image(surface, image, location, scale,  # NOTE: Location is centerpoint
                  rotation, custom_scale=()):  # Ex: pym.display_image(screen, picture_img, (50, 75), 0.8, 0)
    width, height = image.get_width(), image.get_height()
    if custom_scale:
        display_pic = pygame.transform.scale(image, custom_scale)
    else:
        display_pic = pygame.transform.scale(image, (int(width * scale), int(height * scale)))
    display_pic = pygame.transform.rotate(display_pic, rotation)
    x = location[0] - (display_pic.get_width() // 2)
    y = location[1] - (display_pic.get_height() // 2)
    top_left = (x, y)
    surface.blit(display_pic, top_left)


def max_font_size(text, max_width, max_height, font):
    font_size = 1
    font = pygame.font.SysFont(font, 1)
    text_img = font.render(text, True, (0, 0, 0), 1)
    display_rect = text_img.get_rect()
    while (display_rect.width < max_width) and (display_rect.height < max_height):
        font_size += 1
        font = pygame.font.SysFont("arial", font_size)
        text_img = font.render(text, True, (0, 0, 0))
        display_rect = text_img.get_rect()
    return font_size - 1


# NOTE: location is topleft
# text: text you want to display; max_x & max_y: max amount of space text can occupy; default_size: largest font size text will be displayed at; vertical_spacing: amount of pixels between each line
def fit_text(screen, text, font, color, max_x, max_y, default_size, vertical_spacing, blit_location, centered= False):  # Ex. pym.fit_text(screen, 'Hello World', 'arial.ttf', 'black', 300, 100, 40, 10, (100, 100))
    current_size = default_size
    running = True

    while running:
        lines = []
        test_text = ''
        rendered_font = pygame.font.Font(font, current_size)
        text_box = rendered_font.render(text, True, 'black').get_rect()

        if text_box.width >= max_x:
            for word in text.split(" "):
                test_text2 = test_text + " " + word
                test_text_box = rendered_font.render(test_text2, True, 'black').get_rect()
                if test_text_box.width > max_x:
                    lines.append(test_text.strip())
                    test_text = word
                else:
                    test_text = test_text + " " + word
            lines.append(test_text.strip())
        else:
            lines.append(text)

        total_height = 0
        total_width = 0
        for line in lines:
            rendered_font = pygame.font.Font(font, current_size)
            current_text_box = rendered_font.render(line, True, 'black').get_rect()
            y_increase = current_text_box.height
            total_height += current_text_box.height
            total_height += vertical_spacing
            if current_text_box.width > total_width:
                total_width = current_text_box.width
        total_height -= vertical_spacing
        if total_height >= max_y or total_width >= max_x:
            current_size -= 1
        if total_height < max_y and total_width < max_x:
            running = False

    current_y = blit_location[1]
    for line in lines:
        rendered_font = pygame.font.Font(font, current_size)
        text = rendered_font.render(line, True, color)

        if centered:
            current_topleft_x = blit_location[0]
            current_topright_x = blit_location[0] + max_x
            current_midtop_x = (current_topleft_x + current_topright_x) // 2
            if len(lines) == 1:
                current_topleft_y = blit_location[1]
                current_bottomleft_y = blit_location[1] + max_y
                current_midleft_y = (current_topleft_y + current_bottomleft_y) // 2
                text_rect = text.get_rect(center= (current_midtop_x, current_midleft_y))
            else:
                text_rect = text.get_rect(midtop= (current_midtop_x, current_y))
        else:
            text_rect = text.get_rect(topleft= (blit_location[0], current_y))
        screen.blit(text, text_rect)
        current_y += (y_increase + vertical_spacing)



def timer(current_time, total_time, fps):
    current_time += 1
    if current_time >= total_time * fps:
        return current_time, False
    return current_time, True


def timer_bar(screen, current_time, total_time, fps, rect, color):
    time = current_time + 1
    if current_time >= total_time * fps:
        running = False
    else:
        running = True

    if ((time / (total_time * fps)) * rect[2]) >= rect[2]:
        pygame.draw.rect(screen, color, (rect))
        pygame.draw.rect(screen, 'black', rect, 5)
        return time, running

    percentage = (time / (total_time * fps)) * rect[2]
    pygame.draw.rect(screen, color, (rect[0], rect[1], percentage, rect[3]))
    pygame.draw.rect(screen, 'black', rect, 5)
    return time, running




# For Reference:
'''
KEYS

pygame.K_BACKSPACE backspace
pygame.K_CLEAR clear
pygame.K_RETURN return
pygame.K_PAUSE pause
pygame.K_ESCAPE escape
pygame.K_SPACE space
pygame.K_a a
pygame.K_b b
pygame.K_c c
pygame.K_d d
pygame.K_e e
pygame.K_f f
pygame.K_g g
pygame.K_h h
pygame.K_i i
pygame.K_j j
pygame.K_k k
pygame.K_l l
pygame.K_m m
pygame.K_n n
pygame.K_o o
pygame.K_p p
pygame.K_q q
pygame.K_r r
pygame.K_s s
pygame.K_t t
pygame.K_u u
pygame.K_v
pygame.K_w w
pygame.K_x x
pygame.K_y
pygame.K_z z
pygame.K_DELETE delete
pygame.K_KP0 keypad 0
pygame.K_KP1 keypad 1
pygame.K_KP2 keypad 2
pygame.K_KP3 keypad 3
pygame.K_KP4 keypad 4
pygame.K_KP5 keypad 5
pygame.K_KP6 keypad 6
pygame.K_KP7 keypad 7
pygame.K_KP8 keypad 8
pygame.K_KP9 keypad 9
pygame.K_UP up arrow
pygame.K_DOWN down arrow
pygame.K_RIGHT right arrow
pygame.K_LEFT left arrow
pygame.K_INSERT insert
pygame.K_HOME home
'''

'''
DRAW SHAPES

pygame.draw.rect(screen, color, (x, y, width, height))                NOTE: (x,y) is top left corner coordinate
pygame.draw.circle(screen, color, (x, y), radius)                     NOTE: (x,y) is center coordinate
pygame.draw.polygon(screen, color, [(x1, y1), (x2, y2), (x3, y3)])    NOTE: Each point is a tuple within a list
'''
