"""Qikawa Battle: complete Pygame game."""
import math
import random
from datetime import datetime
from pathlib import Path

import pygame


#jackson : paths and directories
BASE_DIR = Path(__file__).resolve().parent
PICTURES_DIR = BASE_DIR / "pictures"
FONTS_DIR = BASE_DIR / "font"
WIDTH, HEIGHT = 1200, 760 #game resolution
FPS = 60
RECRUIT_COST = 200
RECRUIT_DAMAGE = 10
RECRUIT_ANIMATION_MS = 1300

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Qikawa Battle") #gamename
clock = pygame.time.Clock()

#jackson: colour assests 
INK = (82, 54, 75)
PINK = (241, 145, 170)
PALE_PINK = (255, 239, 245)
WHITE = (255, 255, 255)
BLUE = (100, 170, 245)
GOLD = (245, 204, 105)
MUTED = (130, 105, 125)

#jackson: font asset from online - fogus font
def load_font(size):
    try:
        return pygame.font.Font(str(FONTS_DIR / "fogus-round-font.otf"), size)
    except (pygame.error, FileNotFoundError):
        return pygame.font.SysFont("arial", size)

#font sizes
FONT = load_font(23)
SMALL = load_font(18)
TINY = load_font(15)
TITLE = load_font(42)
EVENT_FONT = load_font(19)

#jackson: importing images
def load_img(filename, size=None, alpha=True):
    path = PICTURES_DIR / filename
    img = pygame.image.load(str(path))
    img = img.convert_alpha() if alpha else img.convert()
    if size:
        img = pygame.transform.smoothscale(img, size)
    return img


#jackson:image assest

def fit_img(img, max_w, max_h):
    img_w, img_h = img.get_size()
    scale = min(max_w / img_w, max_h / img_h)
    return pygame.transform.smoothscale(
        img, (max(1, int(img_w * scale)), max(1, int(img_h * scale))))

background_img = load_img("Background.jpg", (WIDTH, HEIGHT), alpha=False)
menu_warrior_img = fit_img(load_img("Warrior_from_svg.png"), 250, 300)
settings_warrior_img = fit_img(load_img("Warrior_from_svg.png"), 150, 180)

#all images saved into the 'pictures' folder in main file
warrior_img= load_img("Warrior_from_svg.png", (100, 92))
tanker_img= load_img("Tank_from_svg.png", (100, 92))
warrior_dead_img= load_img("Warrior_die_from_svg.png", (100, 92))
tanker_dead_img= load_img("Tank_die_from_svg.png", (100, 92))
new_recruit_img= load_img("new_recruit.png", (300,300))
coin_img =load_img("GoldenCoin.png", (38, 38))

#########

def fit_img(img, max_w, max_h):
    img_w, img_h = img.get_size()
    scale= min(max_w / img_w, max_h / img_h)
    return pygame.transform.smoothscale(
        img, (max(1, int(img_w * scale)), max(1, int(img_h * scale))))

#jackson: importing text
def wrap_txt(txt, font, max_width):
    lines = []
    line = ""
    for word in txt.split():
        candidate = f"{line} {word}".strip()
        if font.size(candidate)[0] <= max_width:
            line = candidate
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines

#jackson: buttons reacting to being clicked + round
def rounded_button(rect, label, font=FONT, active=True):
    rect = pygame.Rect(rect)
    fill = PINK if active else (205, 185, 195)
    pygame.draw.rect(screen, fill, rect, border_radius=19)
    pygame.draw.rect(screen, WHITE, rect, width=3, border_radius=19)
    label_img = font.render(label, True, WHITE)
    screen.blit(label_img, label_img.get_rect(center=rect.center))
    return rect

#jackson: raw instruction dialogues
INSTRUCTIONS = ["Hello! Welcome to Qikawa!",
    "It is a simple battle simulator game. To start you must create your characters.",
    "There are two roles: Warrior and Tanker. Warriors have more attack power than Tankers. Tankers have more defense than Warriors.",
    "You only have a total of three slots on your team, so pick the roles tactfully!",
    "After you write the names and select the roles for your team, the gameplay officially begins.",
    "Select the character you want to attack with and select the enemy you want to target each round.",
    "You gain EXP when you do good damage to the enemies! Hitting a critical hit gives you more EXP!",
    "When you gain enough EXP, you level up. When you level up, your attack power and defense increase!",
    "The first team to eliminate everyone from the enemy team is the winner.",
    "That's all! Good luck playing!",]

######## 


#nuha : log folder
LOG_DIR = Path.home() / "Documents" / "Qikawa"
LOG_FILE = LOG_DIR / "battle_log.txt"
try:
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    LOG_FILE.touch(exist_ok=True)
except OSError:
    LOG_FILE = BASE_DIR / "battle_log.txt"

#timestamp for log
def save_log_event(message):
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        with LOG_FILE.open("a", encoding="utf-8") as log_file:
            log_file.write(f"[{stamp}] {message}\n")
    except OSError:
        pass

#########



#dohee: creating base stats for warrior and tanker
def make_ch(role, name, atk_multiplier=1.0):
    if role == "Warrior":
        base_atk = random.randint(5, 20)
        base_def = random.randint(1, 10)
        hp = 100
    else:  # Tanker
        base_atk = random.randint(1, 10)
        base_def = random.randint(5, 15)
        hp = 100
    ch = {"name": name, #user created name
        "role": role,
        "base_atk": base_atk,
        "base_def": base_def,
        "atk_multiplier": atk_multiplier,
        "atk": round(base_atk * atk_multiplier),
        "def": base_def,
        "hp": hp,
        "exp": 0,
        "level": 1,
        "motion_phase": random.uniform(0, math.tau),
        "motion_speed": random.uniform(0.7, 1.15),
        "side_phase": random.uniform(0, math.tau),
        "shake_started_at": -10000,}
    return ch


########

#richelle: list of ai names
AI_NAMES = ["Xx_NoobSlayer_xX", "LagMachine", "SkillIssue", "CampKing",
    "KeyboardWarrior", "HesOneHP", "Password", "ButtonMasher",
    "FinalWarning", "TaxFraud", "UncleDanger", "DivorceLawyer",
    "TotallyHuman", "DebtCollector", "AngryToaster", "NotAI",
    "ExpiredMilk",]

#richelle: rng ai name selection
def make_ai_ch_team(atk_multiplier):
    ai_names = random.sample(AI_NAMES, 3)
    return [make_ch(random.choice(("Warrior", "Tanker")), ai_name, atk_multiplier)
        for ai_name in ai_names]


########


#thierra: exp formulas

def add_exp(ch, exp_gain):
    ch["exp"] += exp_gain

    while ch["exp"] >= 100:
        ch["exp"] -= 100
        ch["level"] += 1

        levels_gained = ch["level"] - 1
        ch["atk"] = round(
            ch["base_atk"]
            * ch["atk_multiplier"]
            * (1 + 0.25 * levels_gained))
        ch["def"] = round(ch["base_def"] * (1 + 0.05 * levels_gained))


#thierra: dmg formula
def apply_dmg(attacker, target):
    rng = random.randint(-5, 10)
    crit = rng == 10 #critical hit when rng rolls 10

    if rng == -5: #miss when rng rolls 0
        dmg = 0
    else:
        dmg = max(1, attacker["atk"] + rng - target["def"])
        if crit:
            dmg *= 2

    target["hp"] = max(0, target["hp"] - dmg)

    attacker_exp_gain = max(0, dmg) #atker gains exp with dmg
    target_exp_gain = target["def"] #enemy gains exp with def

    if dmg > 10:
        target_exp_gain = round(target_exp_gain * 1.20)
    elif dmg <= 0:
        target_exp_gain = round(target_exp_gain * 1.50)

    add_exp(attacker, attacker_exp_gain)
    add_exp(target, target_exp_gain)

    return dmg, rng, crit


#thierra: difficulties for more interactive gameplay
DIFFS = ["Easy", "Normal", "Hard"]
DIFF_TIPS = {"Easy": "On this mode, you start at a 1.5x attack power multiplier! The enemy is at 1x attack power.",
    "Normal": "On this mode, both you and the enemy start at a 1x attack power multiplier!",
    "Hard": "On this mode, both you and the enemy start at a 0.8x attack power multiplier!",}
DIFF_MULTIPLIERS = {"Easy": (1.5, 1.0),
    "Normal": (1.0, 1.0),
    "Hard": (0.8, 0.8),}



#########################
########################



########## main code DO NOT ALTER

#dohee: importing all features into the game
class Game: 
    def __init__(self):
        self.state = "menu"
        self.diff = "Normal"
        self.human_ch_team = []
        self.ai_ch_team = []
        self.name_input = ""
        self.role_choice = "Warrior"
        self.instr_index = 0
        self.instr_started_at = pygame.time.get_ticks()
        self.battle = None
        self.battle_started_at = pygame.time.get_ticks()
        self.paused = False
        self.pause_started_at = None
        self.running = True

#dohee: creating new game
    def start_new_game(self):
        self.state = "create"
        self.name_input = ""
        self.role_choice = "Warrior"
        self.human_ch_team = []
        self.coins = 0
        self.battle = None
        self.paused = False
        self.pause_started_at = None

    #dohee: diffculty application
    def begin_battle(self):
        human_mult, ai_mult = DIFF_MULTIPLIERS[self.diff]
        self.human_ch_team = [make_ch(ch["role"], ch["name"], human_mult)
            for ch in self.human_ch_team]
        self.ai_ch_team = make_ai_ch_team(ai_mult)
        self.battle = BattleFlow()
        self.battle_started_at = pygame.time.get_ticks()
        self.state = "battle"

#dohee: game rules
    def add_human_ch(self):
        name = self.name_input.strip()
        if not name: #no duplicate names
            return
        if any(ch["name"].casefold() == name.casefold() for ch in self.human_ch_team):
            return
        human_mult = DIFF_MULTIPLIERS[self.diff][0] #recieves attack multiplier for game
        self.human_ch_team.append(make_ch(self.role_choice, name, human_mult))
        self.name_input = ""
        if len(self.human_ch_team) == 3: #can't be empty name
            self.begin_battle()


    #dohee: recieves keyboard inputs for EVERYTHING. PLS DON'T CHANGE
    def run_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                continue

            if self.state == "menu":
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    for label, rect in zip(self.menu_labels, self.menu_rects):
                        if not rect.collidepoint(event.pos):
                            continue
                        if label == "New Game":
                            self.start_new_game()
                        elif label == "Resume Game":
                            self.resume_battle()
                        elif label == "Instructions":
                            self.instr_index = 0
                            self.instr_started_at = pygame.time.get_ticks()
                            self.state = "instructions"
                        elif label == "Settings":
                            self.state = "settings"
                        elif label == "Quit Game":
                            self.running = False
                        break

            elif self.state == "settings":
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    self.state = "menu"
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if self.back_rect.collidepoint(event.pos):
                        self.state = "menu"
                    else:
                        for index, rect in enumerate(self.diff_rects):
                            if rect.collidepoint(event.pos):
                                self.diff = DIFFS[index]

            elif self.state == "instructions":
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    self.state = "menu"
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if self.skip_rect.collidepoint(event.pos):
                        self.state = "menu"
                    else:
                        self.instr_index += 1
                        if self.instr_index >= len(INSTRUCTIONS):
                            self.state = "menu"
                        else:
                            self.instr_started_at = pygame.time.get_ticks()

            elif self.state == "create":
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.state = "menu"
                    elif event.key == pygame.K_BACKSPACE:
                        self.name_input = self.name_input[:-1]
                    elif event.key == pygame.K_RETURN:
                        self.add_human_ch()
                    elif event.unicode and event.unicode.isprintable() and len(self.name_input) < 16:
                        self.name_input += event.unicode
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if self.create_back_rect.collidepoint(event.pos):
                        self.state = "menu"
                    elif self.warrior_rect.collidepoint(event.pos):
                        self.role_choice = "Warrior"
                    elif self.tanker_rect.collidepoint(event.pos):
                        self.role_choice = "Tanker"
                    elif self.add_rect.collidepoint(event.pos):
                        self.add_human_ch()

            elif self.state == "battle":
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    self.pause_battle()
                elif event.type == pygame.MOUSEWHEEL:
                    mouse_pos = getattr(event, "pos", pygame.mouse.get_pos())
                    if self.battle.log_view.collidepoint(mouse_pos):
                        self.battle.scroll_log(event.y)
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if self.battle.pause_rect.collidepoint(event.pos):
                        self.pause_battle()
                    elif self.battle.recruit_rect.collidepoint(event.pos):
                        if self.battle.buy_recruit(self.ai_ch_team):
                            self.coins = self.battle.coins
                    else:
                        self.battle.handle_click(event.pos, self.human_ch_team, self.ai_ch_team)

            elif self.state == "end":
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if self.end_menu_rect.collidepoint(event.pos):
                        self.state = "menu"
                    elif self.end_again_rect.collidepoint(event.pos):
                        self.start_new_game()

##############

    #thierra: functional pause button. can be used in the middle of the game
    def pause_battle(self):
        if self.state != "battle" or self.battle is None or self.battle.finished:
            return
        self.paused = True
        self.pause_started_at = pygame.time.get_ticks()
        self.state = "menu"

#thierra: resume button from the main menu
    def resume_battle(self):
        if not self.paused or self.battle is None:
            return
        paused_for = pygame.time.get_ticks() - self.pause_started_at
        self.battle_started_at += paused_for
        self.battle.resolving_until += paused_for
        if self.battle.recruit_started_at is not None:
            self.battle.recruit_started_at += paused_for
        for ch in self.human_ch_team + self.ai_ch_team:
            ch["shake_started_at"] += paused_for
            if "death_started_at" in ch:
                ch["death_started_at"] += paused_for
        self.paused = False
        self.pause_started_at = None
        self.state = "battle"

#thierra: character stats per player/ai in the game
    def show_ch_stats(self, ch, center_x, top_y, selected=False):
        box = pygame.Rect(center_x - 175, top_y, 350, 65)
        pygame.draw.rect(screen, PINK, box, border_radius=17)
        border_color = GOLD if selected else WHITE
        pygame.draw.rect(screen, border_color, box, 3, border_radius=17)

        if ch["hp"] <= 0:
            dead_img = FONT.render("DEAD", True, WHITE)
            screen.blit(dead_img, dead_img.get_rect(center=box.center))
            return

        name_img = TINY.render(ch["name"], True, WHITE)
        screen.blit(name_img, name_img.get_rect(center=(box.centerx, box.y + 11)))
        hp_img = TINY.render(f"HP {ch['hp']}", True, WHITE)
        screen.blit(hp_img, (box.x + 12, box.y + 23))

        atk_img = TINY.render(f"ATK {ch['atk']}", True, WHITE)
        def_img = TINY.render(f"DEF {ch['def']}", True, WHITE)
        lv_img = TINY.render(f"Lv {ch['level']}", True, WHITE)
        screen.blit(atk_img, (box.x + 12, box.y + 43))
        screen.blit(def_img, def_img.get_rect(center=(box.centerx, box.y + 50)))
        screen.blit(lv_img, lv_img.get_rect(topright=(box.right - 12, box.y + 43)))

        track = pygame.Rect(box.x + 10, box.y + 69, 280, 8)
        pygame.draw.rect(screen, (225, 225, 235), track, border_radius=5)
        fill_width = round(track.width * max(0, min(ch["exp"], 100)) / 100)
        if fill_width:
            pygame.draw.rect(screen, BLUE, (track.x, track.y, fill_width, track.height), border_radius=5)
        exp_img = TINY.render(f"LVL {ch['level']}  {ch['exp']}/100", True, INK)
        screen.blit(exp_img, exp_img.get_rect(midleft=(track.right + 7, track.centery)))


###########
    #jackson: menu ui design
    def render_menu(self):
        screen.blit(background_img, (0, 0))

        veil = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        veil.fill((255, 240, 247, 105))
        screen.blit(veil, (0, 0))

        title_img = TITLE.render("QIKAWA BATTLE", True, INK) #title
        screen.blit(title_img, title_img.get_rect(center=(WIDTH // 2, 145)))
        sub_img = FONT.render("A super cute battle adventure", True, MUTED)
        screen.blit(sub_img, sub_img.get_rect(center=(WIDTH // 2, 195)))

        self.menu_rects = []
        self.menu_labels = ["New Game"]

        if self.paused and self.battle is not None and not self.battle.finished:
            self.menu_labels.append("Resume Game") #adds resume button
        self.menu_labels.extend(("Instructions", "Settings", "Quit Game"))

        phase = pygame.time.get_ticks() / 850
        start_y = 216 if len(self.menu_labels) == 5 else 260
        spacing = 82 if len(self.menu_labels) == 5 else 92

        for index, label in enumerate(self.menu_labels):
            rect = pygame.Rect(440, start_y + index * spacing, 320, 66)
            #richelle: buttons bounce animation
            rect.y -= round(2 * math.sin(phase + index * 1.8))
            pygame.draw.rect(screen, (221, 135, 161), rect.move(0, 5), border_radius=20)
            rounded_button(rect, label)
            self.menu_rects.append(rect)
        pygame.display.flip()

    #jackson:  instructions ui by hachiware
    def render_instructions(self):
        screen.blit(background_img, (0, 0))
        elapsed = (pygame.time.get_ticks() - self.instr_started_at) / 1000
        line = INSTRUCTIONS[self.instr_index]
        count = min(len(line), int(elapsed * 32))
        visible = line[:count]
        
        bubble = pygame.Rect(390, 205, 750, 300)
        pygame.draw.rect(screen, (255, 250, 252), bubble, border_radius=28)
        pygame.draw.rect(screen, WHITE, bubble, width=4, border_radius=28)
        pygame.draw.polygon(screen, (255, 250, 252), [(410, 455), (365, 490), (435, 475)])
        pygame.draw.polygon(screen, WHITE, [(410, 455), (365, 490), (435, 475)], 3)

        for row, txt in enumerate(wrap_txt(visible, FONT, bubble.width - 80)):
            txt_img = FONT.render(txt, True, INK)
            screen.blit(txt_img, (bubble.x + 40, bubble.y + 65 + row * 42))

        count_img = SMALL.render(f"{self.instr_index + 1} / {len(INSTRUCTIONS)}", True, MUTED)
        screen.blit(count_img, count_img.get_rect(bottomright=(bubble.right - 24, bubble.bottom - 18)))
        self.skip_rect = rounded_button((1025, 690, 130, 42), "Skip", TINY)

        ###richelle: animation for hachiware bounce in intructions
        bounce_progress = min(elapsed / 0.45, 1.0)
        bounce = 48 * bounce_progress * (1 - bounce_progress)
        warrior_rect = menu_warrior_img.get_rect(midbottom=(225, 650 - int(bounce)))
        screen.blit(menu_warrior_img, warrior_rect)
        pygame.display.flip()

    #jackson: settings ui
    def render_settings(self):
        screen.blit(background_img, (0, 0))
        title_img = TITLE.render("Choose Your Difficulty", True, INK)
        screen.blit(title_img, title_img.get_rect(center=(WIDTH // 2, 115)))

        #richelle: slider for difficulties
        rail = pygame.Rect(350, 280, 500, 24)
        pygame.draw.rect(screen, WHITE, rail.inflate(12, 12), border_radius=20)
        pygame.draw.rect(screen, PINK, rail, border_radius=16)
        selected = DIFFS.index(self.diff)
        knob_x = rail.x + selected * (rail.width // 2)
        pygame.draw.circle(screen, WHITE, (knob_x, rail.centery), 25)
        pygame.draw.circle(screen, PINK, (knob_x, rail.centery), 25, 4)

        self.diff_rects = []
        for index, diff in enumerate(DIFFS):
            center_x = rail.x + index * (rail.width // 2)
            diff_rect = pygame.Rect(center_x - 80, 240, 160, 100)
            self.diff_rects.append(diff_rect)
            color = (205, 85, 130) if diff == self.diff else INK
            diff_img = FONT.render(diff, True, color)
            screen.blit(diff_img, diff_img.get_rect(center=(center_x, 350)))

        warrior_rect = settings_warrior_img.get_rect(midbottom=(185, 620))
        screen.blit(settings_warrior_img, warrior_rect)
        bubble = pygame.Rect(290, 510, 850, 125)
        pygame.draw.rect(screen, (255, 250, 252), bubble, border_radius=24)
        pygame.draw.rect(screen, WHITE, bubble, 4, border_radius=24)
        pygame.draw.polygon(screen, (255, 250, 252), [(310, 570), (270, 600), (325, 608)])
        pygame.draw.polygon(screen, WHITE, [(310, 570), (270, 600), (325, 608)], 3)
        for row, txt in enumerate(wrap_txt(DIFF_TIPS[self.diff], SMALL, bubble.width - 60)):
            txt_img = SMALL.render(txt, True, INK)
            screen.blit(txt_img, (bubble.x + 32, bubble.y + 34 + row * 28))

        self.back_rect = rounded_button((42, 35, 125, 48), "Back", SMALL)
        pygame.display.flip()

    #jackson: new game ui
    def render_create(self):
        screen.blit(background_img, (0, 0))
        title_img = TITLE.render("Build Your Team", True, INK)
        screen.blit(title_img, title_img.get_rect(center=(WIDTH // 2, 100)))
        count_img = FONT.render(f"Character {len(self.human_ch_team) + 1} of 3", True, MUTED)
        screen.blit(count_img, count_img.get_rect(center=(WIDTH // 2, 155)))

        panel = pygame.Rect(280, 195, 640, 450)
        pygame.draw.rect(screen, (255, 250, 252), panel, border_radius=24)
        pygame.draw.rect(screen, PINK, panel, 3, border_radius=24)

        label_img = SMALL.render("Character name", True, INK)
        screen.blit(label_img, (340, 245))
        self.name_rect = pygame.Rect(340, 275, 520, 54)
        pygame.draw.rect(screen, WHITE, self.name_rect, border_radius=12)
        pygame.draw.rect(screen, PINK, self.name_rect, 2, border_radius=12)
        name_img = FONT.render(self.name_input or "Type a name...", True, INK if self.name_input else MUTED)
        screen.blit(name_img, (self.name_rect.x + 16, self.name_rect.y + 12))

        role_img = SMALL.render("Choose a role", True, INK)
        screen.blit(role_img, (340, 360))
        self.warrior_rect = rounded_button((340, 395, 240, 55), "Warrior", active=self.role_choice == "Warrior")
        self.tanker_rect = rounded_button((620, 395, 240, 55), "Tanker", active=self.role_choice == "Tanker")
        self.add_rect = rounded_button((445, 480, 310, 58), "Add Character")

        roster = "Your team: " + (", ".join(ch["name"] for ch in self.human_ch_team) or "not started")
        roster_img = TINY.render(roster, True, INK)
        screen.blit(roster_img, roster_img.get_rect(center=(WIDTH // 2, 575)))
        hint_img = TINY.render("Choose three characters. Press Enter to add each one.", True, MUTED)
        screen.blit(hint_img, hint_img.get_rect(center=(WIDTH // 2, 610)))
        self.create_back_rect = rounded_button((42, 35, 125, 48), "Menu", SMALL)
        pygame.display.flip()

#############
#nuha: recruitment using 200 coins
    def render_battle(self):
        screen.blit(background_img, (0, 0))
        elapsed = (pygame.time.get_ticks() - self.battle_started_at) / 1000

        human_title = FONT.render("YOUR TEAM", True, INK)
        ai_title = FONT.render("AI TEAM", True, INK)
        screen.blit(human_title, human_title.get_rect(center=(250, 35)))
        screen.blit(ai_title, ai_title.get_rect(center=(950, 35)))

        self.battle.recruit_rect = pygame.Rect(455, 12, 290, 48)
        recruit_ready = (self.battle.coins >= RECRUIT_COST
            and not self.battle.recruit_used
            and not self.battle.finished
            and self.battle.selected_human_index is None
            and pygame.time.get_ticks() >= self.battle.resolving_until)
        rounded_button(self.battle.recruit_rect,
            "Send Warrior  •  200 coins" if not self.battle.recruit_used else "Warrior charging...",
            SMALL,active=recruit_ready,)
        screen.blit(coin_img, (self.battle.recruit_rect.right + 10, 16))
        coins_img = SMALL.render(str(self.battle.coins), True, INK)
        screen.blit(coins_img, (self.battle.recruit_rect.right + 54, 25))

        round_img = TITLE.render(f"ROUND {self.battle.round_number}", True, INK)
        screen.blit(round_img, round_img.get_rect(center=(600, 330)))

        slots = [55, 230, 405]
        for index, ch in enumerate(self.human_ch_team):
            self.show_battle_ch(ch, 250, slots[index], elapsed,
                                self.battle.selected_human_index == index)
        for index, ch in enumerate(self.ai_ch_team):
            self.show_battle_ch(ch, 950, slots[index], elapsed, False)

        self.battle.pause_rect = pygame.Rect(18, 12, 132, 48)
        rounded_button(self.battle.pause_rect, "Pause", SMALL)



##########
    #richelle: animation for recruited character
        if self.battle.recruit_started_at is not None:
            recruit_elapsed = pygame.time.get_ticks() - self.battle.recruit_started_at
            if recruit_elapsed < RECRUIT_ANIMATION_MS:
                progress = recruit_elapsed / RECRUIT_ANIMATION_MS
                recruit_x = round(-65 + (WIDTH + 130) * progress)
                recruit_y = 330 + round(math.sin(progress * math.tau * 2) * 12)
                recruit_rect = new_recruit_img.get_rect(center=(recruit_x, recruit_y))
                screen.blit(new_recruit_img, recruit_rect)
            else:
                self.battle.recruit_started_at = None

        self.battle.show_log()
        pygame.display.flip()

    #richelle: fighting animations
    def show_battle_ch(self, ch, center_x, slot_y, elapsed, selected=False):
        phase = elapsed * ch["motion_speed"] + ch["motion_phase"]
        now = pygame.time.get_ticks()
        shake_elapsed = now - ch["shake_started_at"]

        if 0 <= shake_elapsed < 1000:
            lunge_progress = shake_elapsed / 1000
            lunge = math.sin(lunge_progress * math.pi) * 220
            shake_x = math.sin(shake_elapsed * 0.09) * 13
            shake_y = math.cos(shake_elapsed * 0.11) * 9
            offset_x = round(ch.get("lunge_dir", 0) * lunge + shake_x)
            offset_y = round(shake_y)
        else:
            offset_x = round(math.sin(elapsed * 0.65 + ch["side_phase"]) * 3)
            offset_y = round(math.sin(phase) * 5)

        #richelle: death animation
        if ch["role"] == "Warrior":
            img = warrior_img if ch["hp"] > 0 else warrior_dead_img
        else:
            img = tanker_img if ch["hp"] > 0 else tanker_dead_img

        if ch["hp"] <= 0 and "death_started_at" in ch:
            death_progress = min((now - ch["death_started_at"]) / 1400, 1.0)
            spin_angle = 1080 * (1 - (1 - death_progress) ** 3)
            img = pygame.transform.rotate(img, spin_angle)

        img_rect = img.get_rect(center=(center_x + offset_x, slot_y + 55 + offset_y))
        screen.blit(img, img_rect)
        self.show_ch_stats(ch, center_x, slot_y + 95, selected)


#######

    #jackson: end screen ui
    def render_end(self):
        screen.blit(background_img, (0, 0))
        veil = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        veil.fill((255, 240, 247, 130))
        screen.blit(veil, (0, 0))
        box = pygame.Rect(250, 170, 700, 420)
        pygame.draw.rect(screen, (255, 250, 252), box, border_radius=28)
        pygame.draw.rect(screen, PINK, box, 3, border_radius=28)
        title = TITLE.render(self.battle.result or "Battle complete!", True, INK)
        screen.blit(title, title.get_rect(center=(WIDTH // 2, 280)))
        self.end_again_rect = rounded_button((350, 440, 220, 60), "New Game")
        self.end_menu_rect = rounded_button((630, 440, 220, 60), "Main Menu")
        pygame.display.flip()

#nuha: looping the game 
    def mainloop(self): 
        while self.running:
            clock.tick(FPS)
            if self.state == "menu":
                self.render_menu()
            elif self.state == "instructions":
                self.render_instructions()
            elif self.state == "settings":
                self.render_settings()
            elif self.state == "create":
                self.render_create()
            elif self.state == "battle":
                self.battle.update(self.human_ch_team, self.ai_ch_team)
                if self.battle.finished: 
                    self.state = "end"
                self.render_battle()
            elif self.state == "end":
                self.render_end()
            self.run_events()

        pygame.quit() #quits game


class BattleFlow:
    def __init__(self): #dohee: initialises in game logs
        self.selected_human_index = None
        self.round_number = 1
        self.resolving_until = 0
        self.ai_pending = False
        self.finished = False
        self.result = None
        self.log_scroll = 0
        self.log_content_height = 0
        self.log_view = pygame.Rect(40, 630, 1120, 100)
        self.log_entries = []
        self.coins = 0
        self.recruit_used = False
        self.recruit_started_at = None
        self.recruit_hit_done = False
        self.recruit_rect = pygame.Rect(455, 12, 290, 48)
        self.add_log("Select a human character, then choose an AI target.")

        #######

    #nuha: purchasing recruit
    def buy_recruit(self, ai_ch_team):
        now = pygame.time.get_ticks()
        if (self.finished
            or self.recruit_used
            or self.coins < RECRUIT_COST
            or self.selected_human_index is not None
            or now < self.resolving_until):
            return False

        if not any(ch["hp"] > 0 for ch in ai_ch_team):
            return False

        self.coins -= RECRUIT_COST
        self.recruit_used = True
        self.recruit_started_at = now
        self.recruit_hit_done = False
        self.resolving_until = now + RECRUIT_ANIMATION_MS
        self.ai_pending = True
        self.add_log("Usagi charges in for one sweeping attack!", "crit")
        return True
    #nuha: recruit -10dmg per enemy
    def resolve_recruit_hit(self, ai_ch_team):
        if self.recruit_hit_done:
            return
        self.recruit_hit_done =True
        for ai_ch in ai_ch_team:
            if ai_ch["hp"] <= 0:
                continue
            actual_dmg =min(RECRUIT_DAMAGE, ai_ch["hp"])
            ai_ch["hp"] =max(0, ai_ch["hp"] - RECRUIT_DAMAGE)
            ai_ch["shake_started_at"] =pygame.time.get_ticks()
            ai_ch["lunge_dir"] =1
            self.add_log(f"Usagi hit {ai_ch['name']} for {actual_dmg} damage!",
                "crit",)
            if ai_ch["hp"] <= 0:
                ai_ch.setdefault("death_started_at", pygame.time.get_ticks())
                self.add_log(f"{ai_ch['name']} was defeated!", "dead")



    #jackson: in game log
    def add_log(self, txt, kind="normal"):
        self.log_entries.append({"txt": txt, "kind": kind})
        save_log_event(txt)

        #jackson: in game logs
    def show_log(self): 
        box = pygame.Rect(25, 590, 1150, 155)
        pygame.draw.rect(screen, (255, 250, 252), box, border_radius=18)
        pygame.draw.rect(screen, PINK, box, 3, border_radius=18)
        title_img = SMALL.render("BATTLE LOG  •  Scroll to review events", True, INK)
        screen.blit(title_img, (box.x + 18, box.y + 10))

        self.log_view = pygame.Rect(box.x + 18, box.y + 38, box.width - 36, box.height - 50)
        rows = []
        for entry in reversed(self.log_entries):
            special = entry["kind"] in ("crit", "miss", "dead")
            font = EVENT_FONT if special else TINY
            color = INK
            if entry["kind"] == "crit":
                color = (190, 65, 110)
            elif entry["kind"] == "miss":
                color = (90, 115, 160)
            elif entry["kind"] == "dead":
                color = (135, 85, 105)

            for txt_line in wrap_txt(entry["txt"], font, self.log_view.width - 12):
                rows.append((txt_line, font, color))
            rows.append(("", None, None))
       ###################

       #richelle: scroll through self log in the game and lets you see previous logs
        self.log_content_height = sum(font.get_linesize() if font else 7 for _, font, _ in rows)
        max_scroll = max(0, self.log_content_height - self.log_view.height)
        self.log_scroll = max(0, min(self.log_scroll, max_scroll))
        prior_clip = screen.get_clip()
        screen.set_clip(self.log_view)
        txt_y = self.log_view.y - self.log_scroll
        for txt_line, font, color in rows:
            if font is None:
                txt_y += 7
                continue
            txt_img = font.render(txt_line, True, color)
            screen.blit(txt_img, (self.log_view.x + 5, txt_y))
            txt_y += font.get_linesize()
        screen.set_clip(prior_clip)

    #richelle: scrolling logs
    def scroll_log(self, wheel_steps):
        max_scroll = max(0, self.log_content_height - self.log_view.height)
        self.log_scroll = max(0, min(max_scroll, self.log_scroll - wheel_steps * 40))
    #####################

    #thierra: seection for attack
    def handle_click(self, pos, human_ch_team, ai_ch_team):
        now = pygame.time.get_ticks()
        if now < self.resolving_until or self.finished:
            return

        slots = [55, 230, 405]
        if self.selected_human_index is None:
            for ch_index, slot_y in enumerate(slots):
                human_rect = pygame.Rect(70, slot_y, 360, 175)
                if human_rect.collidepoint(pos):
                    ch = human_ch_team[ch_index]
                    if ch["hp"] <= 0:
                        self.add_log("That human character is DEAD.")
                        return
                    self.selected_human_index = ch_index
                    self.add_log(f"{ch['name']} is ready to attack.")
                    return
        else:
            for ai_index, slot_y in enumerate(slots):
                ai_rect = pygame.Rect(770, slot_y, 360, 175)
                if ai_rect.collidepoint(pos):
                    human_ch = human_ch_team[self.selected_human_index]
                    ai_ch = ai_ch_team[ai_index]
                    if ai_ch["hp"] <= 0:
                        self.add_log("That AI character is DEAD.")
                        return

                    dmg, rng, crit = apply_dmg(human_ch, ai_ch)
                    self.coins += dmg
                    human_ch["shake_started_at"] = now
                    ai_ch["shake_started_at"] = now
                    human_ch["lunge_dir"] = 1
                    ai_ch["lunge_dir"] = -1
                    self.resolving_until = now + 1000
                    self.ai_pending = True
                    self.selected_human_index = None
                    self.log_attack(human_ch, ai_ch, dmg, rng, crit)
                    self.check_result(human_ch_team, ai_ch_team)
                    return
                
    #thierra: informs player of dmg done in eye catching texts
    def log_attack(self, attacker, target, dmg, rng, crit):
        if rng == -5:
            self.add_log(f"{attacker['name']} MISSED {target['name']}!", "miss")
        elif crit:
            self.add_log(f"CRITICAL! {attacker['name']} hit {target['name']} for {dmg} damage!",
                "crit",)
        else:
            self.add_log(f"{attacker['name']} hit {target['name']} for {dmg} damage.")
        if target["hp"] <= 0:
            target.setdefault("death_started_at", pygame.time.get_ticks())
            self.add_log(f"{target['name']} was defeated!", "dead")
    #thierra: checks results
    def check_result(self, human_ch_team, ai_ch_team):
        if all(ch["hp"] <= 0 for ch in ai_ch_team):
            self.finished = True
            self.ai_pending = False
            self.result = "Your team wins!"
            self.add_log(self.result, "crit")
        elif all(ch["hp"] <= 0 for ch in human_ch_team):
            self.finished = True
            self.ai_pending = False
            self.result = "AI team wins!"
            self.add_log(self.result, "crit")
    #thierra: advances battle
    def update(self, human_ch_team, ai_ch_team):
        now = pygame.time.get_ticks()
        if (self.recruit_started_at is not None
            and not self.recruit_hit_done
            and now - self.recruit_started_at >= 500):
            self.resolve_recruit_hit(ai_ch_team)
            self.check_result(human_ch_team, ai_ch_team)
        if not self.ai_pending or now < self.resolving_until or self.finished:
            return
        
        if self.recruit_used:
            self.recruit_used = False
            self.recruit_started_at = None
        
        alive_ai = [ch for ch in ai_ch_team if ch["hp"] > 0]
        alive_human = [ch for ch in human_ch_team if ch["hp"] > 0]
        if not alive_ai or not alive_human:
            self.check_result(human_ch_team, ai_ch_team)
            return

        attacker = random.choice(alive_ai)
        target = random.choice(alive_human)
        dmg, rng, crit = apply_dmg(attacker, target)
        attacker["shake_started_at"] = now
        target["shake_started_at"] = now
        attacker["lunge_dir"] = -1
        target["lunge_dir"] = 1
        self.resolving_until = now + 1000
        self.ai_pending = False
        self.log_attack(attacker, target, dmg, rng, crit)
        self.check_result(human_ch_team, ai_ch_team)
        self.round_number += 1


if __name__ == "__main__":
    Game().mainloop()