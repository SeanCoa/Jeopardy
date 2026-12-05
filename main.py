import json
import pygame

from data import *
from pygameModules import display_image

pygame.init()
pygame.font.init()

width, height = 2200, 1100
screen = pygame.display.set_mode((width, height), pygame.HWSURFACE|pygame.DOUBLEBUF|pygame.RESIZABLE)
pygame.display.set_caption('Jeopardy!')

j_blue = (6, 12, 233)
light_j_blue = (17, 95, 244)
j_yellow = (235, 190, 0)
title_j_font = pygame.font.Font('j_font.ttf', 200)

title_image = pygame.image.load("title_background_2.jpeg")

global isMuted

def home_screen():
    global isMuted

    if not isMuted:
        file = 'sounds/intro_sound.mp3'
        pygame.init()
        pygame.mixer.init()
        pygame.mixer.music.load(file)
        pygame.mixer.music.play()

    while True:
        width, height = screen.get_width(), screen.get_height()

        display_image(screen, title_image, (width // 2, height // 2), 0.8, 0, (width, height))

        if not isMuted:
            if not pygame.mixer.music.get_busy():
                file = 'sounds/intro_sound.mp3'
                pygame.init()
                pygame.mixer.init()
                pygame.mixer.music.load(file)
                pygame.mixer.music.play()

        go_button = pygame.Rect(0, 0, width // 4, height // 5.5)
        go_button.center = (width // 2, height // (1100/920))
        go_button_text = pygame.font.Font('j_font.ttf', int(((width*height)/(2200*1100)) * 200)).render('PLAY', True, j_yellow)
        go_button_rect = go_button_text.get_rect(center=(width // 2, height // (1100/920)))

        pygame.draw.rect(screen, light_j_blue, go_button)
        screen.blit(go_button_text, go_button_rect)

        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if go_button_rect.collidepoint(pygame.mouse.get_pos()):
                    pygame.mixer.music.stop()
                    board_screen()

            if event.type == pygame.QUIT:
                quit()

        pygame.display.update()


def board_screen():
    global isMuted

    score = 0

    current_round = 'Jeopardy!'

    if not isMuted:
        file = 'sounds/load_board_sound.mp3'
        pygame.init()
        pygame.mixer.init()
        pygame.mixer.music.load(file)
        pygame.mixer.music.play()
        pygame.event.wait()

    categories = (load_categories(load_questions(), current_round))

    while True:

        width, height = screen.get_width(), screen.get_height()

        answered_counter = 0
        screen.fill(j_blue)

        print_headers(screen, categories, width, height)
        buttons = print_question_values(screen, categories, width, height)
        score = get_clicked(screen, buttons, categories, score, current_round, width, height)

        if score >= 0:
            pym.display_text_center(screen, '$' + str(score), (width // 2, height // 1.1), 'white', 'j_font.ttf', int(((width*height)/(2200*1100)) * 90))
        else:
            pym.display_text_center(screen, '$' + str(score), (width // 2, height // 1.1), 'red', 'j_font.ttf', int(((width*height)/(2200*1100)) * 90))



        for category in categories:
            for clue in category:
                if clue['isAnswered']:
                    answered_counter += 1
        if answered_counter >= 30 and current_round == 'Jeopardy!':
            dj_title_screen(score)
            current_round = 'Double Jeopardy!'

            if not isMuted:
                file = 'sounds/load_board_sound.mp3'
                pygame.mixer.music.load(file)
                pygame.mixer.music.play()
                pygame.event.wait()
                print("TEMP")

            categories = (load_categories(load_questions(), current_round))
        elif answered_counter >= 30 and current_round == 'Double Jeopardy!':
            if score > 0:
                pre_wager_screen(score, categories)  # this was changed from wager_screen
            else:
                final_screen(score)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit()

        pygame.display.update()


def clue_screen():
    global isMuted

    screen.fill(j_blue)

    while True:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()

        pygame.display.update()


def dj_title_screen(score):
    global isMuted

    running = True
    while running:
        screen.fill(j_blue)

        width, height = screen.get_width(), screen.get_height()

        title_text = pygame.font.Font('j_font.ttf', int(((width*height)/(2200*1100)) * 200)).render('Double Jeopardy!', True, j_yellow)
        title_rect = title_text.get_rect(center=(width // 2, height // (1100/300)))
        screen.blit(title_text, title_rect)

        if int(score) >= 0:
            pym.display_text_center(screen, '$' + str(score), (width // 2, height//1.1), 'white', 'j_font.ttf', int(((width*height)/(2200*1100)) * 90))
        else:
            pym.display_text_center(screen, '$' + str(score), (width // 2, height//1.1), 'red', 'j_font.ttf', int(((width*height)/(2200*1100)) * 90))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
        pygame.display.update()
        pygame.time.wait(1500)
        running = False

def pre_wager_screen(score, categories):
    global isMuted

    screen.fill(j_blue)

    width, height = screen.get_width(), screen.get_height()

    title_text = pygame.font.Font('j_font.ttf', int(((width * height) / (2200 * 1100)) * 200)).render('Final Jeopardy!', True, j_yellow)
    title_rect = title_text.get_rect(center=(width // 2, height//(1100/300)))
    screen.blit(title_text, title_rect)

    pygame.draw.rect(screen, light_j_blue, ((width//(2200/700)), (height//(1100/500)), (width//(2200/800)), (height//(1100/200))))

    pym.display_text(screen, 'Total: $' + str(score), ((width//(2200/700)), (height//(1100/1000))), 'white', 'j_font.ttf', int(((width*height)/(2200*1100)) * 60))

    if not isMuted:
        voice_line = "We come now to final Jeopardy, where your category will be:"
        tts = gtts.gTTS(voice_line)
        tts.save('speech_file.mp3')

        pygame.mixer.music.load('speech_file.mp3')
        pygame.mixer.music.play()
        pygame.event.wait()
        print("TEMP")

    while True:

        screen.fill(j_blue)

        width, height = screen.get_width(), screen.get_height()

        title_text = pygame.font.Font('j_font.ttf', int(((width * height) / (2200 * 1100)) * 200)).render('Final Jeopardy!', True, j_yellow)
        title_rect = title_text.get_rect(center=(width // 2, (height//(1100/300))))
        screen.blit(title_text, title_rect)

        pygame.draw.rect(screen, light_j_blue, ((width//(2200/700)), (height//(1100/500)), (width//(2200/800)), (height//(1100/200))))

        pym.display_text(screen, 'Total: $' + str(score), ((width//(2200/700)), (height//(1100/1000))), 'white', 'j_font.ttf', int(((width*height)/(2200*1100)) * 60))

        if not pygame.mixer.music.get_busy():
            wager_screen(score, categories)

def wager_screen(score, categories):
    global isMuted

    clue = load_fj_clue(load_questions())
    counter = 0

    user_input = ''
    reminder = False

    if not isMuted:
        file = 'sounds/fj_category_sound.mp3'
        pygame.init()
        pygame.mixer.init()
        pygame.mixer.music.load(file)
        pygame.mixer.music.play()
        pygame.event.wait()

        voice_line = str(clue['category'])
        tts = gtts.gTTS(voice_line)
        tts.save('speech_file.mp3')

        pygame.mixer.music.load('speech_file.mp3')
        pygame.mixer.music.play()
        pygame.event.wait()

        voice_line = 'Please make your wager'
        tts = gtts.gTTS(voice_line)
        tts.save('speech_file.mp3')

        pygame.mixer.music.load('speech_file.mp3')
        pygame.mixer.music.play()

    while True:

        screen.fill(j_blue)

        width, height = screen.get_width(), screen.get_height()

        title_text = pygame.font.Font('j_font.ttf', int(((width * height) / (2200 * 1100)) * 200)).render('Final Jeopardy!', True, j_yellow)
        title_rect = title_text.get_rect(center=(width // 2, (height//(1100/300))))
        screen.blit(title_text, title_rect)

        pygame.draw.rect(screen, light_j_blue, ((width // (2200 / 700)), (height // (1100 / 500)), (width // (2200 / 800)), (height // (1100 / 200))))
        pym.fit_text(screen, clue['category'], 'j_font.ttf', 'white', (width // (2200 / 800)), (height // (1100 / 200)), 90, 20, ((width // (2200 / 700)), (height // (1100 / 500))), True)
        pym.display_text(screen, 'Wager:', ((width // (2200 / 700)), (height // (1100 / 740))), 'white', 'j_font.ttf', int(((width*height)/(2200*1100)) * 60))
        pygame.draw.rect(screen, 'black', ((width // (2200 / 700)), (height // (1100 / 825)), (width // (2200 / 875)), (height // (1100 / 75))), int(((width*height)/(2200*1100)) * 5))

        rendered_font = pygame.font.Font('bold.ttf', int(((width*height)/(2200*1100)) * 55))
        display_text = rendered_font.render(user_input, True, 'white')
        display_rect = display_text.get_rect(topleft=((width // (2200 / 710)), (height // (1100 / 840))))
        screen.blit(display_text, display_rect)

        pym.display_text(screen, 'Total: $' + str(score), ((width // (2200 / 700)), (height // (1100 / 1000))), 'white', 'j_font.ttf', int(((width*height)/(2200*1100)) * 60))

        if reminder:
            counter += 1
            pym.display_text(screen, 'Enter Valid Wager', ((width // (2200 / 700)), (height // (1100 / 925))), 'white', 'j_font.ttf', int(((width*height)/(2200*1100)) * 40))
            if counter >= 100:
                reminder = False

        for event in pygame.event.get():  # for each event that occurs
            if event.type == pygame.KEYDOWN:  # if a key is pushed down
                if event.key == pygame.K_RETURN and (user_input.strip().replace('$', '').replace(',', '')).isnumeric():
                    wager = int(user_input.strip().replace('$', '').replace(',', ''))
                    if wager > score or wager < 0:
                        reminder = True
                        counter = 0
                    else:
                        new_score = display_wager_clue(screen, clue['question'], clue['category'], wager, clue['answer'], score, clue['air_date'], True)
                        final_screen(new_score)
                elif event.key == pygame.K_RETURN and not (user_input.strip().replace('$', '').replace(',', '')).isnumeric():
                    reminder = True
                    counter = 0
                elif event.key == pygame.K_BACKSPACE:  # if backspace is pressed
                    user_input = user_input[:-1]  # remove the last letter of the user's guess
                else:  # as long as a guess has not already been submitted
                    user_input += event.unicode  # add the letter pressed to the user's guess
            if event.type == pygame.QUIT:
                quit()

        pygame.display.update()


def final_screen(score):
    global isMuted

    highScore = False
    while True:
        screen.fill(j_blue)

        width, height = screen.get_width(), screen.get_height()

        title_text = pygame.font.Font('j_font.ttf', int(((width * height) / (2200 * 1100)) * 200)).render('Jeopardy!', True, j_yellow)
        title_rect = title_text.get_rect(center=(width // 2, (height // (1100 / 300))))
        screen.blit(title_text, title_rect)

        if score > 0:
            pym.display_text_center(screen, 'Congratulations!', ((width // (2200 / 1100)), (height // (1100 / 500))), 'white', 'j_font.ttf', int(((width * height) / (2200 * 1100)) * 90))
        else:
            pym.display_text_center(screen, 'YOU SUCK LOSER!', ((width // (2200 / 1100)), (height // (1100 / 500))), 'white', 'j_font.ttf', int(((width * height) / (2200 * 1100)) * 90))
            
        pym.display_text_center(screen, 'Final Score: $' + str(score), ((width // (2200 / 1100)), (height // (1100 / 640))), 'white', 'j_font.ttf', int(((width * height) / (2200 * 1100)) * 60))
        pym.display_text_center(screen, stats, ((width // (2200/1100)), (height // (1100/780))), 'white', 'j_font.ttf', int(((width * height) / (2200 * 1100)) * 40))

        if score > json.load(open('score_save.json')):
            highScore = True

        if highScore:
            pym.display_text_center(screen, "New High Score", ((width // (2200/1100)), (height // (1100/780))), 'white', 'j_font.ttf', int(((width*height) / (2200 * 1100)) * 90))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                print(stats)
                if highScore:
                    with open('score_save.json', 'w') as file:
                        json.dump(score, file)
                quit()
        pygame.display.update()


def main():
    global isMuted
    
    while True:

        home_screen()


main()
