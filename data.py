import random
import pygame
import pygameModules as pym
import json
import gtts

global isMuted
isMuted = False
global stats

stats = {
    'answered': 0,
    'passed': 0,
    'correct_answers': 0,
    'incorrect_answers': 0,
    'dailyDoubles': 0
}

def load_questions():  # return a list of all clues
    global isMuted

    f = open('j.json')  # open json file
    data = json.load(f)  # store its data

    clues = []  # create a list to store the newly formatted clues
    for i in data:  # for each clue
        try:  # try to check if there is a note
            if i['notes'] != "":  # if there is a special note for the clue
                continue  # skip over this clue
        except Exception:  # if the note key does not exist
            continue  # skip over this clue

        try:  # try to check if the clue is corrupted (i.e. not converted from .tsv to .json properly)
            if "\t" in i['category'] or "\t" in i['answer'] or "\t" in i['question']:  # if it was not
                continue  # skip over this clue
        except Exception:  # if either of those 3 keys does not exist
            continue  # skip over this clue
        current_clue = {}  # open a dict for new clue data

        # remap new data to fit old format
        current_clue['category'] = i['category']
        current_clue['air_date'] = i['air_date']
        current_clue['question'] = i['answer']
        current_clue['value'] = i['clue_value']
        current_clue['answer'] = i['question']
        if i['round'] == "1":
            current_clue['round'] = 'Jeopardy!'
        if i['round'] == "2":
            current_clue['round'] = 'Double Jeopardy!'
        if i['round'] == "3":
            current_clue['round'] = 'Final Jeopardy!'
        current_clue['show_number'] = 0  # placeholder (new json file does not contain show number data)
        current_clue['isAnswered'] = False
        current_clue['isDailyDouble'] = False

        if int(current_clue['air_date'][:4])<= 2015:
            pass
        if int(current_clue['air_date'][:4]) > 2015:
            clues.append(current_clue)
    print(len(clues))
    return clues

def load_categories(clue_list, round):
    global isMuted

    output = []
    for i in range(6):
        running = True
        while running:

            specific_clue = random.choice(clue_list)
            specific_category = specific_clue['category']
            specific_round = specific_clue['round']

            while specific_round != round:
                specific_clue = random.choice(clue_list)
                specific_category = specific_clue['category']
                specific_round = specific_clue['round']

            j_occupied200 = False
            j_occupied400 = False
            j_occupied600 = False
            j_occupied800 = False
            j_occupied1000 = False
            dj_occupied400 = False
            dj_occupied800 = False
            dj_occupied1200 = False
            dj_occupied1600 = False
            dj_occupied2000 = False


            clues = clue_list
            random.shuffle(clues)
            current_cat_list = []

            for clue in clues:

                current_round = clue['round']
                current_category = clue['category']

                if clue['value'] is not None:
                    current_value = clue['value'].replace('$', '').replace(',', '')
                    current_value = int(current_value)
                    if current_round == specific_round:
                        if current_category == specific_category:

                            if specific_round == 'Jeopardy!':
                                if current_value == 200 and j_occupied200 is False:
                                    j_occupied200 = True
                                    current_cat_list.append(clue)
                                if current_value == 400 and j_occupied400 is False:
                                    j_occupied400 = True
                                    current_cat_list.append(clue)
                                if current_value == 600 and j_occupied600 is False:
                                    j_occupied600 = True
                                    current_cat_list.append(clue)
                                if current_value == 800 and j_occupied800 is False:
                                    j_occupied800 = True
                                    current_cat_list.append(clue)
                                if current_value == 1000 and j_occupied1000 is False:
                                    j_occupied1000 = True
                                    current_cat_list.append(clue)
                            if specific_round == 'Double Jeopardy!':
                                if current_value == 400 and dj_occupied400 is False:
                                    dj_occupied400 = True
                                    current_cat_list.append(clue)
                                if current_value == 800 and dj_occupied800 is False:
                                    dj_occupied800 = True
                                    current_cat_list.append(clue)
                                if current_value == 1200 and dj_occupied1200 is False:
                                    dj_occupied1200 = True
                                    current_cat_list.append(clue)
                                if current_value == 1600 and dj_occupied1600 is False:
                                    dj_occupied1600 = True
                                    current_cat_list.append(clue)
                                if current_value == 2000 and dj_occupied2000 is False:
                                    dj_occupied2000 = True
                                    current_cat_list.append(clue)

            if specific_round == 'Jeopardy!':
                if j_occupied200 and j_occupied400 and j_occupied600 and j_occupied800 and j_occupied1000:
                    output.append(current_cat_list)
                    running = False

            if specific_round == 'Double Jeopardy!':
                if dj_occupied400 and dj_occupied800 and dj_occupied1200 and dj_occupied1600 and dj_occupied2000:
                    output.append(current_cat_list)
                    running = False

    if round == 'Jeopardy!':
        flat_list = [x for xs in output for x in xs]
        dd_clue = random.choice(flat_list)
        dd_clue['isDailyDouble'] = True

    if round == 'Double Jeopardy!':
        flat_list = [x for xs in output for x in xs]
        random.shuffle(flat_list)
        dd_clue1 = flat_list.pop()

        random.shuffle(flat_list)
        dd_clue2 = flat_list.pop()
        while dd_clue2['category'] == dd_clue1['category']:
            random.shuffle(flat_list)
            dd_clue2 = flat_list.pop()

        dd_clue1['isDailyDouble'] = True
        dd_clue2['isDailyDouble'] = True

    return output

def load_fj_clue(clue_list):
    global isMuted

    output = []
    for clue in clue_list:
        if clue['round'] == 'Final Jeopardy!':
            output.append(clue)
    return random.choice(output)



def print_headers(screen, categories, width, height):
    global isMuted

    light_j_blue = (17, 95, 244)

    current_x = (width//(2200/70))
    for category in categories:

        pygame.draw.rect(screen, light_j_blue, (current_x, (height//(1100/50)), (width//(2200/300)), (height//(1100/125))))  # header rect
        pym.fit_text(screen, category[0]['category'], 'j_font.ttf', 'white', (width//(2200/300)), (height//(1100/125)), 60, height//(1100/10), (current_x, height//(1100/50)), True)  # header text


        current_x += (width//(2200/350))

def print_question_values(screen, categories, width, height):
    global isMuted

    light_j_blue = (17, 95, 244)
    j_yellow = (235, 190, 0)

    button_list = []

    current_x = (width//(2200/70))
    for category in categories:
        new_list = []
        for clue in category:
            clue['value'] = int(str(clue['value']).replace('$', '').replace(',', '').strip())  # replace each value with its int form
            new_list.append(clue)
        category = sorted(new_list, key=lambda d: d['value'])  # arrange clues in ascending value order

        current_y = (height//(1100/200))
        for clue in category:
            clue_rect = pygame.draw.rect(screen, light_j_blue, (current_x, current_y, (width//(2200/300)), (height//(1100/125))))
            if not clue['isAnswered']:
                pym.fit_text(screen, "$" + str(clue['value']), 'j_font.ttf', j_yellow, clue_rect.width, clue_rect.height, 90, 0, (clue_rect.x, clue_rect.y), True)
                current_value = clue['value']
                current_category = clue['category']
                current_question = clue['question']
                current_answer = clue['answer']
                isDailyDouble = clue['isDailyDouble']
                current_date = clue['air_date']
                button_list.append([current_category, current_value, clue_rect, current_question, current_answer, isDailyDouble, current_date])

            current_y += (height//(1100/150))

        current_x += (width//(2200/350))

    return button_list


def get_clicked(screen, button_list, categories, score, round, width, height):
    global isMuted

    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for button in button_list:
                current_category = button[0]
                current_value = button[1]
                current_rect = button[2]
                current_question = button[3]
                current_answer = button[4]
                isDailyDouble = button[5]
                current_date = button[6]
                if current_rect.collidepoint(pygame.mouse.get_pos()):
                    if isDailyDouble:
                        score = daily_double_wager(screen, current_question, current_category, current_answer, categories, score, round, current_date)
                    else:
                        score = display_clue(screen, current_question, current_category, current_value, current_answer, categories, score, current_date)
        if event.type == pygame.QUIT:
            quit()
    return score


def display_clue(screen, question, category, value, answer, categories, score, air_date):
    global isMuted

    j_blue = (6, 12, 233)
    light_j_blue = (17, 95, 244)
    j_yellow = (235, 190, 0)

    running = True
    revealled = False

    for current_category in categories:
        for clue in current_category:
            if clue['category'] == category:
                if clue['question'] == question:
                    clue['isAnswered'] = True

    question = question.upper()
    question = question.replace('\\', '')
    answer = answer.title()
    answer = answer.replace("\\", "")

    answered = passed = False
    if not isMuted:
        voice_question = question.replace("<BR />", "")
        voice_question = voice_question.replace("-", " ")
        voice_question = voice_question.lower()
        if ("of the clue crew" in question.lower()) or ("of clew crew" in question.lower()):
            print("\n")
            voice_question = question[question.index(")")+1:]
        print(voice_question)
        tts = gtts.gTTS(voice_question)
        tts.save('speech_file.mp3')

        file = 'speech_file.mp3'
        pygame.mixer.init()
        pygame.mixer.music.load(file)
        pygame.mixer.music.play()

    while running:

        width, height = screen.get_width(), screen.get_height()

        screen.fill(j_blue)

        mute_button = pygame.draw.rect(screen, light_j_blue, ((width // (2200 / 1900)), (height // (1100 / 950)), (width // (2200 / 200)), (height // (1100 / 100))))
        if isMuted:
            pym.fit_text(screen, "UNMUTE", "j_font.ttf", 'white', mute_button.width, mute_button.height, 200, 0,
                         (mute_button.x, mute_button.y), True)
        else:
            pym.fit_text(screen, "MUTE", "j_font.ttf", 'white', mute_button.width, mute_button.height, 200, 0,
                         (mute_button.x, mute_button.y), True)

        if revealled and answered:
            pygame.draw.rect(screen, light_j_blue, ((width // (2200 / 700)), (height // (1100 / 875)), (width // (2200 / 800)), (height // (1100 / 100))))
            pym.fit_text(screen, str(answer), 'bold.ttf', 'white', (width // (2200 / 780)), (height // (1100 / 100)), 60, (height // (1100 / 20)), ((width // (2200 / 700)), (height // (1100 / 875))), True)
            correct_button = pygame.draw.rect(screen, 'green', ((width // (2200 / 700)), (height // (1100 / 1000)), (width // (2200 / 300)), (height // (1100 / 50))))
            wrong_button = pygame.draw.rect(screen, 'red', ((width // (2200 / 1200)), (height // (1100 / 1000)), (width // (2200 / 300)), (height // (1100 / 50))))
            pygame.mixer.music.stop()

        if revealled and passed:
            pygame.draw.rect(screen, light_j_blue, ((width // (2200 / 700)), (height // (1100 / 875)), (width // (2200 / 800)), (height // (1100 / 100))))
            pym.fit_text(screen, str(answer), 'bold.ttf', 'white', (width // (2200 / 780)), (height // (1100 / 100)), 60, (height // (1100 / 20)), ((width // (2200 / 700)), (height // (1100 / 875))), True)
            continue_button = pygame.draw.rect(screen, light_j_blue, ((width // (2200 / 800)), (height // (1100 / 1000)), (width // (2200 / 600)), (height // (1100 / 60))))
            pym.display_text_center(screen, 'CONTINUE', ((width // (2200 / 1100)), (height // (1100 / 1030))), 'white', 'j_font.ttf', int(((width * height) / (2200 * 1100)) * 50))
            pygame.mixer.music.stop()

        if not revealled:
            pass_button = pygame.draw.rect(screen, light_j_blue, ((width // (2200 / 700)), (height // (1100 / 925)), (width // (2200 / 350)), (height // (1100 / 100))))
            pym.fit_text(screen, 'PASS', 'j_font.ttf', 'white', (width // (2200 / 350)), (height // (1100 / 100)), int(((width * height) / (2200 * 1100)) * 80), (height // (1100 / 20)), ((width // (2200 / 700)), (height // (1100 / 925))), True)

            answer_button = pygame.draw.rect(screen, light_j_blue, ((width // (2200 / 1150)), (height // (1100 / 925)), (width // (2200 / 350)), (height // (1100 / 100))))
            pym.fit_text(screen, 'ANSWER', 'j_font.ttf', 'white', (width // (2200 / 350)), (height // (1100 / 100)), int(((width * height) / (2200 * 1100)) * 80), (height // (1100 / 20)), ((width // (2200 / 1150)), (height // (1100 / 925))), True)

        pym.display_text(screen, f"{air_date[5:7]}-{air_date[8:]}-{air_date[:4]}", ((width // (2200 / 20)), (height // (1100 / 1000))), 'white', 'j_font.ttf', int(((width * height) / (2200 * 1100)) * 60))

        result = ''
        paren = 0
        for ch in question:
            if ch == '<':
                paren = paren + 1
                result = result + '<'
            elif (ch == '>') and paren:
                result = result + '>'
                paren = paren - 1
            elif not paren:
                result += ch
        question = result.replace('<', '').replace('>', '')

        bg_rect = pygame.Rect(0,0, (width // (2200 / 800)), (height // (1100 / 700)))
        bg_rect.midtop = ((width // (2200 / 1100)), (height // (1100 / 150)))
        pygame.draw.rect(screen, light_j_blue, bg_rect)
        pym.fit_text(screen, str(question), 'bold.ttf', 'white', (width // (2200 / 780)), (height // (1100 / 680)), 60, (height // (1100 / 20)), ((width // (2200 / 710)), (height // (1100 / 160))), True)

        cat_rect = pygame.Rect(0, 0, (width // (2200 / 800)), (height // (1100 / 75)))
        cat_rect.midtop = ((width // (2200 / 1100)), (height // (1100 / 50)))
        pygame.draw.rect(screen, light_j_blue, cat_rect)
        pym.fit_text(screen, str(category), 'j_font.ttf', j_yellow, (width // (2200 / 800)), (height // (1100 / 75)), 60, (height // (1100 / 20)), ((width // (2200 / 700)), (height // (1100 / 50))), True)



        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN and revealled == False:
                answered = True
                revealled = True
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if mute_button.collidepoint(pygame.mouse.get_pos()):
                    print("CLICK")
                    if isMuted:
                        isMuted = False
                        print("UNMUTED")
                    else:
                        isMuted = True
                        print("MUTED")
                if revealled:
                    if answered:
                        if correct_button.collidepoint(pygame.mouse.get_pos()):
                            stats["correct_answers"] += 1
                            stats["answered"] += 1
                            score += int(value)
                            running = False
                        if wrong_button.collidepoint(pygame.mouse.get_pos()):
                            stats["incorrect_answers"] += 1
                            stats["answered"] += 1
                            score -= int(value)
                            running = False
                    if passed:
                        if continue_button.collidepoint(pygame.mouse.get_pos()):
                            stats["passed"] += 1
                            running = False
                if pass_button.collidepoint(pygame.mouse.get_pos()):
                    passed = True
                    revealled = True
                if answer_button.collidepoint(pygame.mouse.get_pos()):
                    answered = True
                    revealled = True
            elif event.type == pygame.QUIT:
                quit()

        pygame.display.update()
    return score


def daily_double_wager(screen, question, category, answer, categories, score, round, air_date):
    global isMuted

    j_blue = (6, 12, 233)
    light_j_blue = (17, 95, 244)
    j_yellow = (235, 190, 0)

    width, height = screen.get_width(), screen.get_height()

    title_j_font = pygame.font.Font('j_font.ttf', int(((width * height) / (2200 * 1100)) * 200))

    counter = 0

    user_input = ''
    reminder = False

    for current_category in categories:
        for clue in current_category:
            if clue['category'] == category:
                if clue['question'] == question:
                    clue['isAnswered'] = True

    if not isMuted:
        file = 'sounds/dd_sound.mp3'
        pygame.init()
        pygame.mixer.init()
        pygame.mixer.music.load(file)
        pygame.mixer.music.play()
        pygame.event.wait()

    running = True
    while running:
        screen.fill(j_blue)

        width, height = screen.get_width(), screen.get_height()

        title_text = title_j_font.render('Daily Double!', True, j_yellow)
        title_rect = title_text.get_rect(center=((width // (2200 / 1100)), (height // (1100 / 300))))
        screen.blit(title_text, title_rect)

        pygame.draw.rect(screen, light_j_blue, ((width // (2200 / 700)), (height // (1100 / 500)), (width // (2200 / 800)), (height // (1100 / 200))))
        pym.fit_text(screen, category, 'j_font.ttf', 'white', (width // (2200 / 800)), (height // (1100 / 200)), 90, 20, ((width // (2200 / 700)), (height // (1100 / 500))), True)
        pym.display_text(screen, 'Wager:', ((width // (2200 / 700)), (height // (1100 / 740))), 'white', 'j_font.ttf', int(((width * height) / (2200 * 1100)) * 60))
        pygame.draw.rect(screen, 'black', ((width // (2200 / 700)), (height // (1100 / 825)), (width // (2200 / 875)), (height // (1100 / 75))), int(((width * height) / (2200 * 1100)) * 5))

        rendered_font = pygame.font.Font('bold.ttf', int(((width * height) / (2200 * 1100)) * 55))
        display_text = rendered_font.render(user_input, True, 'white')
        display_rect = display_text.get_rect(topleft=((width // (2200 / 710)), (height // (1100 / 840))))
        screen.blit(display_text, display_rect)

        pym.display_text(screen, 'Total: $' + str(score), ((width // (2200 / 700)), (height // (1100 / 1000))), 'white', 'j_font.ttf', int(((width * height) / (2200 * 1100)) * 60))

        if reminder:
            counter += 1
            pym.display_text(screen, 'Enter Valid Wager', ((width // (2200 / 700)), (height // (1100 / 925))), 'white', 'j_font.ttf', int(((width * height) / (2200 * 1100)) * 40))
            if counter >= 100:
                reminder = False

        for event in pygame.event.get():  # for each event that occurs
            if event.type == pygame.KEYDOWN:  # if a key is pushed down
                if event.key == pygame.K_RETURN and (user_input.strip().replace('$', '').replace(',', '')).isnumeric():
                    wager = int(user_input.strip().replace('$', '').replace(',', ''))
                    if round == 'Jeopardy!':
                        if score <= 1000 and wager > 1000:
                            reminder = True
                            counter = 0
                        elif wager > score and score >= 1000:
                            reminder = True
                            counter = 0
                        elif wager < 5:
                            reminder = True
                            counter = 0
                        else:
                            new_score = display_wager_clue(screen, question, category, wager, answer,
                                                           score, air_date, False)
                            running = False
                    if round == 'Double Jeopardy!':
                        if score <= 2000 and wager > 2000:
                            reminder = True
                            counter = 0
                        elif wager > score and score >= 2000:
                            reminder = True
                            counter = 0
                        elif wager < 5:
                            reminder = True
                            counter = 0
                        else:
                            new_score = display_wager_clue(screen, question, category, wager, answer,
                                                           score, air_date, False)
                            running = False

                elif event.key == pygame.K_RETURN and not (
                user_input.strip().replace('$', '').replace(',', '')).isnumeric():
                    reminder = True
                    counter = 0
                elif event.key == pygame.K_BACKSPACE:  # if backspace is pressed
                    user_input = user_input[:-1]  # remove the last letter of the user's guess
                else:  # as long as a guess has not already been submitted
                    user_input += event.unicode  # add the letter pressed to the user's guess
            if event.type == pygame.QUIT:
                quit()

        pygame.display.update()
    return new_score

def display_wager_clue(screen, question, category, value, answer, score, air_date, isFJ):
    global isMuted

    j_blue = (6, 12, 233)
    light_j_blue = (17, 95, 244)
    j_yellow = (235, 190, 0)

    running = True
    revealled = False

    question = question.upper()
    question = question.replace("\\", "")
    answer = answer.title()
    answer = answer.replace("\\", "")

    if not isMuted:
        voice_question = question.replace("<BR />", "")
        voice_question = voice_question.replace("-", " ")
        if isFJ:  # most recent edit
            voice_question = voice_question + " . You have thirty seconds. Good luck!"
        tts = gtts.gTTS(voice_question)
        tts.save('speech_file.mp3')

        file = 'speech_file.mp3'
        pygame.mixer.init()
        pygame.mixer.music.load(file)
        pygame.mixer.music.play()


    while running:
        screen.fill(j_blue)

        width, height = screen.get_width(), screen.get_height()

        mute_button = pygame.draw.rect(screen, light_j_blue, ((width // (2200 / 1900)), (height // (1100 / 950)), (width // (2200 / 200)), (height // (1100 / 100))))
        if isMuted:
            pym.fit_text(screen, "UNMUTE", "j_font.ttf", 'white', mute_button.width, mute_button.height, 200, 0,
                         (mute_button.x, mute_button.y), True)
        else:
            pym.fit_text(screen, "MUTE", "j_font.ttf", 'white', mute_button.width, mute_button.height, 200, 0,
                         (mute_button.x, mute_button.y), True)

        if not isMuted:
            if isFJ and not pygame.mixer.music.get_busy():
                if not pygame.mixer.music.get_busy():
                    file = 'sounds/fj_sound.mp3'
                    pygame.init()
                    pygame.mixer.init()
                    pygame.mixer.music.load(file)
                    pygame.mixer.music.play()

        if revealled:
            if not isMuted:
                pygame.mixer.music.stop()

            pygame.draw.rect(screen, light_j_blue, ((width // (2200 / 700)), (height // (1100 / 875)), (width // (2200 / 800)), (height // (1100 / 100))))
            pym.fit_text(screen, str(answer), 'bold.ttf', 'white', (width // (2200 / 780)), (height // (1100 / 100)), 90, 20, ((width // (2200 / 700)), (height // (1100 / 875))), True)
            correct_button = pygame.draw.rect(screen, 'green', ((width // (2200 / 700)), (height // (1100 / 1000)), (width // (2200 / 300)), (height // (1100 / 50))))
            wrong_button = pygame.draw.rect(screen, 'red', ((width // (2200 / 1200)), (height // (1100 / 1000)), (width // (2200 / 300)), (height // (1100 / 50))))

        if not revealled:
            answer_button = pygame.draw.rect(screen, light_j_blue, ((width // (2200 / 700)), (height // (1100 / 925)), (width // (2200 / 800)), (height // (1100 / 100))))
            pym.fit_text(screen, 'ANSWER', 'j_font.ttf', 'white', (width // (2200 / 800)), (height // (1100 / 100)), 80, 20, ((width // (2200 / 700)), (height // (1100 / 925))), True)

        pym.display_text(screen, str(air_date), ((width // (2200 / 20)), (height // (1100 / 1000))), 'white', 'j_font.ttf', int(((width * height) / (2200 * 1100)) * 60))

        result = ''
        paren = 0
        for ch in question:
            if ch == '<':
                paren = paren + 1
                result = result + '<'
            elif (ch == '>') and paren:
                result = result + '>'
                paren = paren - 1
            elif not paren:
                result += ch
        question = result.replace('<', '').replace('>', '')

        bg_rect = pygame.Rect(0,0, (width // (2200 / 800)), (height // (1100 / 700)))
        bg_rect.midtop = ((width // (2200 / 1100)), (height // (1100 / 150)))
        pygame.draw.rect(screen, light_j_blue, bg_rect)
        pym.fit_text(screen, str(question), 'bold.ttf', 'white', (width // (2200 / 780)), (height // (1100 / 680)), 60, 20, ((width // (2200 / 710)), (height // (1100 / 160))), True)

        cat_rect = pygame.Rect(0, 0, (width // (2200 / 800)), (height // (1100 / 75)))
        cat_rect.midtop = ((width // (2200 / 1100)), (height // (1100 / 50)))
        pygame.draw.rect(screen, light_j_blue, cat_rect)
        pym.fit_text(screen, str(category), 'j_font.ttf', j_yellow, (width // (2200 / 800)), (height // (1100 / 75)), 60, 20, ((width // (2200 / 700)), (height // (1100 / 50))), True)

        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN and revealled == False:
                revealled = True
                pygame.mixer.music.stop()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if mute_button.collidepoint(pygame.mouse.get_pos()):
                    print("CLICK")
                    if isMuted:
                        isMuted = False
                        print("UNMUTED")
                    else:
                        isMuted = True
                        print("MUTED")
                if revealled:
                    if correct_button.collidepoint(pygame.mouse.get_pos()):
                        stats["correct_answers"] += 1
                        stats["answered"] += 1
                        if not isFJ:
                            stats["dailyDoubles"] += 1
                        score += int(value)
                        running = False
                    if wrong_button.collidepoint(pygame.mouse.get_pos()):
                        stats["incorrect_answers"] += 1
                        stats["answered"] += 1
                        score -= int(value)
                        running = False
                if answer_button.collidepoint(pygame.mouse.get_pos()):
                    revealled = True
            elif event.type == pygame.QUIT:
                quit()

        pygame.display.update()
    return score







