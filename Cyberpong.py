import turtle
import random
import time
import pygame
import os
pygame.mixer.init()


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SOUNDS_DIR = os.path.join(BASE_DIR, "sounds")


if not os.path.exists(SOUNDS_DIR):
    raise FileNotFoundError(f"Dossier 'sounds' introuvable dans {BASE_DIR}")


intro_music = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "intro.wav"))
lvl_up_music = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "Lvl_up.wav"))
rebond_sound = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "rebond.wav"))
mur_sound = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "mur.wav"))
niveau_sound = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "niveau.wav"))
flash_sound = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "flash.wav"))
obstacle_sound = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "obstacle.wav"))
gameover_sound = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "gameover.wav"))


music_tracks = {
    "no_debuff": pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "No_Debuff.wav")),
    "shrinking_virus": pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "Shrinking_Virus.wav")),
    "hyper_worm": pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "Hyper_Worm.wav")),
    "crazy_virus": pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "Crazy_Virus.wav")),
    "interference": pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "Interference.wav")),
    "trojan_distortion": pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "Trojan_Distortion.wav")),
    "firewall_block": pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "Firewall_Block.wav")),
    "critical_error": pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "Critical_Error.wav")),
}


def check_sounds():
    for name, sound in music_tracks.items():
        if sound is None:
            print(f"Erreur : musique {name} introuvable !")
    required_sounds = [intro_music, lvl_up_music, rebond_sound, mur_sound,
                       niveau_sound, flash_sound, obstacle_sound, gameover_sound]
    for s in required_sounds:
        if s is None:
            print("Erreur : un son principal est introuvable !")

check_sounds()

def debuff_label(debuff_key):
    return debuff_key.replace("_", " ").title()

lvl_up_music = pygame.mixer.Sound("sounds/Lvl_up.wav")
rebond_sound = pygame.mixer.Sound("sounds/rebond.wav")
mur_sound = pygame.mixer.Sound("sounds/mur.wav")
niveau_sound = pygame.mixer.Sound("sounds/niveau.wav")
flash_sound = pygame.mixer.Sound("sounds/flash.wav")
obstacle_sound = pygame.mixer.Sound("sounds/obstacle.wav")
gameover_sound = pygame.mixer.Sound("sounds/gameover.wav")

win = turtle.Screen()
win.title("CyberPong")
win.bgcolor("#0b0c2a")
win.setup(width=1000, height=700)
win.tracer(0)

current_music = None
game_started = False
touche_droite = False
touche_gauche = False
shake_fort =False
obstacle_actif = False
obstacle = None
flash_intense = False
flash_suspendu = False
start_time = None
boot_freeze = False
rules_started = False
skip_mode = False
overlay = None


colors = ["#00CED1", "#FF69B4", "#32CD32", "#FFD700", "#FFA500"]
raquette_colors = ["cyan", "magenta", "yellow", "orange", "lime"]
debuffs_possibles = ["shrinking_virus",
                     "hyper_worm",
                     "crazy_virus",
                     "interference",
                     "trojan_distortion",
                     "firewall_block",
                     "critical_error",]


limite_x = 450
limite_y = 300
mouse_y = 0
mouse_x = 0
rebonds = 1
rebonds_balle = 0
niveau = 1
rebonds_par_niveau = 3
taille_raquette = 5
taille_balle = 1
vitesse_bonus = 1.0
firewall_size = 1
score = 0
angle_aleatoire = 0.0
debuff_index = 0
firewall_size = 1

cadre = turtle.Turtle()
cadre.hideturtle()
cadre.speed(0)
cadre.color("white")
cadre.penup()

leftplayer = turtle.Turtle()
leftplayer.speed(0)
leftplayer.shape("square")
leftplayer.color("cyan")
leftplayer.shapesize(stretch_wid=5, stretch_len=1)
leftplayer.penup()
leftplayer.goto(-limite_x, 0)
leftplayer.hideturtle()

rightplayer = turtle.Turtle()
rightplayer.speed(0)
rightplayer.shape("square")
rightplayer.color("magenta")
rightplayer.shapesize(stretch_wid=5, stretch_len=1)
rightplayer.penup()
rightplayer.goto(limite_x, 0)
rightplayer.hideturtle()

balle = turtle.Turtle()
balle.speed(0)
balle.shape("circle")
balle.color("lime")
balle.penup()
balle.goto(0, 0)
balle.dx = 2.5
balle.dy = 2.5
balle.hideturtle()

score_pen = turtle.Turtle()
score_pen.hideturtle()
score_pen.penup()
score_pen.goto(0, 310)
score_pen.color("white")

pen = turtle.Turtle()
pen.hideturtle()

title_pen = turtle.Turtle()
title_pen.hideturtle()
title_pen.penup()

rules_pen = turtle.Turtle()
rules_pen.hideturtle()
rules_pen.penup()

debuff_pen = turtle.Turtle()
debuff_pen.hideturtle()
debuff_pen.penup()
debuff_pen.goto(-450, 320)

chrono_pen = turtle.Turtle()
chrono_pen.hideturtle()
chrono_pen.penup()

skip_hint = turtle.Turtle()
skip_hint.hideturtle()
skip_hint.penup()
skip_hint.color("white")
skip_hint.goto(450, 270)
skip_hint.write("[Press ESC to skip]", align="right", font=("Courier", 12, "normal"))

def dessiner_lignes():
    global limite_x, limite_y, cadre, boot_freeze
    if boot_freeze :
        return
    cadre.clear()
    cadre.goto(-limite_x, limite_y)
    cadre.pendown()
    cadre.forward(2*limite_x)
    cadre.penup()
    cadre.goto(-limite_x, -limite_y)
    cadre.pendown()
    cadre.forward(2*limite_x)
    cadre.penup()

def follow_mouse(event):
    global mouse_x, mouse_y
    mouse_y = win.window_height()/2 - event.y
    mouse_x = event.x - win.window_width()/2
    if mouse_y > limite_y: mouse_y = limite_y
    if mouse_y < -limite_y: mouse_y = -limite_y

lines_boot_part1 = ["System Booting............ [OK]",
                    "Loading CyberPong Core Modules ....."]

def show_boot_sequence_part1(callback=None):
    title_pen.clear()
    title_pen.goto(0, 300)
    title_pen.color("#FF00FF")
    title_pen.write("CYBER PONG", align="center", font=("Courier", 36, "bold"))

    def show_line(i=0):
        if i < len(lines_boot_part1):
            type_text_display(rules_pen, lines_boot_part1[i], -400, 200, delay=30, callback=lambda: show_line(i+1))
        else:
            if callback:
                win.ontimer(callback, 10)
    show_line()

def type_text_display(turtle_pen, text, x, y, delay=25, display_time=700, index=0, callback=None, clear=True):
    global skip_mode
    if skip_mode:
        return
    if index == 0:
        if clear:
            turtle_pen.clear()
        turtle_pen.goto(x, y)
        turtle_pen.color("lime")
    turtle_pen.write(text[:index], align="left", font=("Courier", 16, "normal"))
    if index < len(text):
        win.ontimer(lambda: type_text_display(turtle_pen, text, x, y, delay, display_time, index+1, callback, clear), delay)
    else:
        if callback:
            win.ontimer(callback, display_time)
        elif clear:
            win.ontimer(lambda: turtle_pen.clear(), display_time)

def type_text_persistent(turtle_pen, text, x, y, delay=1, index=0, callback=None):
    global skip_mode
    if skip_mode:
        return    
    turtle_pen.goto(x, y)
    turtle_pen.color("#FFA500")
    turtle_pen.write(text[:index], align="left", font=("Courier", 16, "normal"))
    if index < len(text):
        win.ontimer(lambda: type_text_persistent(turtle_pen, text, x, y, delay, index+1, callback), delay)
    elif callback:
        win.ontimer(callback, 200)

lines = [
    ">>> cd /tmp/virusX",
    ">>> sudo nmap -A -sS -sU -p- -Pn -T0 --paranoid -oA scans/cyberpong_full 192.168.56.101",
    "[*] Initiating Nmap reconnaissance on target 192.168.56.101",
    "22/tcp    open  ssh       OpenSSH 7.4p1 Debian 10 (protocol 2.0)",
    "53/udp    open  domain    ISC BIND 9.11",
    "53/tcp    open  domain    ISC BIND 9.11",
    "80/tcp    open  http      Apache httpd 2.4.25",
    "443/tcp   open  https     Apache httpd 2.4.25",
    "3306/tcp  open  mysql     MySQL 5.7.29",
    "25/tcp    open  smtp      Postfix smtpd",
    "[*] Nmap scan complete. All ports enumerated.",
    ">>> ssh CyberPong@192.168.56.101",
    "[*] Trying to connect to 192.168.56.101 on port 22...",
    "ssh: connect to host 192.168.56.101 port 22: Connection established",
    "[*] SSH Protocol Version: 2.0",
    "[*] SSH Banner: OpenSSH_7.4p1 Debian-10+deb9u7",
    "[*] Host Key Algorithm: RSA",
    "[*] Fingerprint: SHA256:AbCdEfGhIjKlMnOpQrStUvWxYz1234567890",
    "Permission denied, please try again.",
    "[X] Failed to login as admin via SSH",
    "[*] Preparing brute-force attack with Hydra...",
    ">>> hydra -l CyberPong -P /usr/share/wordlists/virus_payload.txt ssh://192.168.56.101",
    "[*] Hydra v9.2 starting at 2025-09-18 12:00:00",
    "[*] Target: 192.168.56.101   Login: CyberPong   Protocol: ssh",
    "[*] Using wordlist: /usr/share/wordlists/virus_payload.txt",
    "[*] Starting bruteforce...",
    "[X] Trying password: '123456' ... failed",
    "[X] Trying password: 'password' ... failed",
    "[X] Trying password: 'admin123' ... failed",
    "[X] Trying password: 'pwned123' ... failed",
    "[X] Trying password: 'let_me_in' ... failed",
    "[+] Password found: CyberPong2025",
    "[+] Login successful: CyberPong@192.168.56.101",
    "[*] Establishing SSH session...",
    ">>> Connected to CyberPong server. Access granted.",
    ">>> Bypassing CyberPong firewall...",
    ">>> ufw status",
    "[*] Status: active",
    "[*] Denying all incoming connections by default",
    ">>> ufw allow 3306/tcp",
    ">>> Rule added: allow MySQL port",
    ">>> ufw allow 80,443/tcp",
    ">>> Rule added: allow HTTP/HTTPS ports",
    "[*] Firewall bypass complete. Ports open for exploitation.",
    ">>> mysql -u CyberPong -p -h 192.168.56.101",
    "[*] Enter password: ********",
    ">>> Connected to CyberPong MySQL 5.7.29",
    ">>> USE cyberpong_core;",
    "[*] Database selected",
    ">>> SELECT * FROM virus_modules;",
    "[*] Found modules: shrinking_virus, hyper_worm, crazy_virus, trojan_distortion",
    ">>> UPDATE virus_modules SET status='active' WHERE name='shrinking_virus';",
    "[+] Module shrinking_virus initialized",
    ">>> UPDATE virus_modules SET status='active' WHERE name='hyper_worm';",
    "[+] Module hyper_worm initialized",
    ">>> UPDATE virus_modules SET status='active' WHERE name='crazy_virus';",
    "[+] Module crazy_virus initialized",
    ">>> UPDATE virus_modules SET status='active' WHERE name='trojan_distortion';",
    "[+] Module trojan_distortion initialized",
    "[*] All virus modules activated. CyberPong core modules destabilized",
    "[*] All virus payloads deployed successfully.",
    "[!] Memory overheating detected...",
    "[!] CPU throttling engaged...",
    "[*] Critical system instability imminent...",
    "[*] System integrity compromised. Critical failure approaching...",
    ">>> SYSTEM FAILURE IMMINENT",
    "[!] Memory usage critical: 98%",
    "[!] RAM FATAL ERROR...",
    "[!] CPU Temperature Critical: 182°C",
    "[*] Kernel panic detected...",
    "[!] Critical services terminated...",
    "[!] Disk sectors failing...",
    "[!] Display corruption detected...",
    "[*] Reboot attempt failed",
    "[!] CRITICAL ERROR: SYSTEM",
    "[!] ERROR 0xDEADCAFE",
    "[!] SYSTEM32 FILES CORRUPTED",
    "[!] All processes terminated",
    "[!] SYSTEM CONTROL LOST"]

hack_header = ["[ALERT] From JN13 To CyberPong :    ",
               " ",
               "[ALERT] Security Breach ! Contact our developer at :  ",
               " ",
               " ||  jeremie.nagi@epitech.eu  ||  or  ||  +33 7.88.29.43.03  ||                                                                                    ",]
               
hack_header2 = ["   Initializing hack sequence....................."]


def hack_terminal():
    global overlay, width, height, boot_freeze, skip_mode
    if skip_mode :
        return
    skip_hint.clear()
    boot_freeze = True
    title_pen.clear()
    rules_pen.clear()
    cadre.clear()
    win.bgcolor("black")
    overlay = turtle.Turtle()
    overlay.hideturtle()
    overlay.speed(0)
    overlay.penup()
    width = win.window_width()
    height = win.window_height()
    overlay.color("lime")
    type_hack_header(0, 0, callback=lambda: type_hack_header(0, 0, callback=start_scan, header=hack_header2))

def type_hack_header(letter_index=0, line_index=0, callback=None, header=None):
    global overlay, width, height, skip_mode
    if skip_mode:
        return
    if header is None:
        header = hack_header
    if line_index >= len(header):
        if callback:
            win.ontimer(callback, 1)
        return
    MAX_VISIBLE_LINES = int(height // 20) - 4
    first = max(0, line_index - MAX_VISIBLE_LINES)
    overlay.clear()
    y_start = height // 2 - 60
    for i in range(first, line_index):
        y = y_start - 30 - (i - 1) * 30 if i > 0 else y_start
        overlay.goto(-width // 2 + 20, y)
        overlay.color("lime")
        overlay.write(header[i], font=("Courier", 17, "normal"))
    y = y_start - 30 - (line_index - 1) * 35 if line_index > 0 else y_start
    display_text = header[line_index][:letter_index]
    if random.random() < 0.06:
        dx = random.randint(-2, 2)
        dy = random.randint(-6, 6)
        overlay.goto(-width // 2 + 20 + dx, y + dy)
        overlay.color(random.choice(["white", "red"]))
    else:
        overlay.goto(-width // 2 + 20, y)
        overlay.color("lime")
    overlay.write(display_text, font=("Courier", 18, "normal"))
    if letter_index < len(header[line_index]):
        win.ontimer(lambda: type_hack_header(letter_index + 1, line_index, callback, header), 30)
    elif line_index < len(header) - 1:
        win.ontimer(lambda: type_hack_header(0, line_index + 1, callback, header), 250)
    else:
        if callback:
            win.ontimer(callback, 500)

def type_line(index=0, line_index=0):
    global overlay, width, height, lines, skip_mode
    if skip_mode:
        return
    MAX_VISIBLE_LINES = int(height // 20) - 4
    y_start = height // 2 - 50
    first = max(0, line_index - MAX_VISIBLE_LINES)
    overlay.clear()
    x = -width // 2 + 20
    for i in range(first, line_index):
        overlay.goto(x, y_start - (i - first) * 20)
        if "[!]" in lines[i]:
            overlay.color("red")
        elif "[X]" in lines[i]:
            overlay.color("orange")
        elif "[+]" in lines[i]:
            overlay.color("cyan")
        else:
            overlay.color("lime")
        overlay.write(lines[i], align="left", font=("Courier", 12, "normal"))
    current_line = lines[line_index]
    overlay.goto(x, y_start - (line_index - first) * 20)
    if "[!]" in current_line:
        overlay.color("red")
    elif "[X]" in current_line:
        overlay.color("orange")
    elif "[+]" in current_line:
        overlay.color("cyan")
    else:
        overlay.color("lime")
    overlay.write(current_line[:index], align="left", font=("Courier", 12, "normal"))
    if index < len(current_line):
        win.ontimer(lambda: type_line(index + 1, line_index), 4)
    elif line_index < len(lines) - 1:
        win.ontimer(lambda: type_line(0, line_index + 1), 4)
    else:
        win.ontimer(finish_terminal, 800)

def start_scan():
    type_line(0, 0)

def finish_terminal():
    global overlay, boot_freeze
    overlay.clear()
    boot_freeze = False
    win.bgcolor("#0b0c2a")
    dessiner_lignes()
    glitchy_title_random(title_pen, "CYBER PONG")
    show_boot_sequence_part2(callback=finish_boot_sequence)

lines_boot_part2 = ["Stabilizing Arena ...",
                    "Warning : Anomalies Detected !",
                    ">>> Welcome, Operator !"]

def show_boot_sequence_part2(callback=None):
    global skip_mode
    if skip_mode:
            return
    def glitch_line_text(letter_index=0, line_index=0):
        if line_index >= len(lines_boot_part2):
            if callback:
                win.ontimer(callback, 200)
            return
        line = lines_boot_part2[line_index]
        display_text = line[:letter_index]
        rules_pen.clear()
        x = -400
        y = 200
        if random.random() < 0.16:
            dx = random.randint(-5, 5)
            dy = random.randint(-8, 8)
            rules_pen.goto(x + dx, y + dy)
            rules_pen.color(random.choice(["lime", "cyan", "magenta", "yellow", "red", "white"]))
        else:
            rules_pen.goto(x, y)
            rules_pen.color("lime")
        rules_pen.write(display_text, font=("Courier", 16, "normal"))
        if letter_index < len(line):
            win.ontimer(lambda: glitch_line_text(letter_index + 1, line_index), 40)
        else:
            win.ontimer(lambda: glitch_line_text(0, line_index + 1), 700)
    glitch_line_text(0, 0)

def glitchy_title_random(title_pen, text, step=0, appear=True):
    appear_times = [0, 150, 300, 1200, 200, 150, 400, 1200, 100, 100, 500, 0]
    disappear_times = [800, 300, 100, 1000, 200, 200, 100, 1500, 50, 100, 1200]
    if rules_started or step >= len(appear_times):
        title_pen.clear()
        title_pen.goto(0, 300)
        title_pen.color("#FF00FF")
        title_pen.write(text, align="center", font=("Courier", 36, "bold"))
        return
    if appear:
        title_pen.clear()
        title_pen.goto(0, 300)
        title_pen.color(random.choice(["#FF00FF", "#00FFFF", "#FFFF00"]))
        title_pen.write(text, align="center", font=("Courier", 36, "bold"))
        delay = appear_times[step]
    else:
        title_pen.clear()
        delay = disappear_times[step]
    win.ontimer(
        lambda: glitchy_title_random(title_pen, text, step + (0 if appear else 1), not appear), delay)

def hide_then_next_step(title_pen, text, x, y, step, appear_times, disappear_times):
    if rules_started:
        title_pen.clear()
        return
    title_pen.clear()
    index = (step - 1) % len(disappear_times)
    win.ontimer(lambda: glitchy_title_random(title_pen, text, x, y, step), disappear_times[index])

def finish_boot_sequence():
    global rules_started
    rules_started = True
    rules_pen.clear()
    show_rules()

def show_rules():
    global rules_started
    rules_started = True
    title_pen.clear()
    title_pen.goto(0, 300)
    title_pen.color("#FF00FF")
    title_pen.write("CYBER PONG", align="center", font=("Courier", 36, "bold"))
    rules_pen.clear()
    type_text_display(rules_pen, ">>> Cyber Pong Initialized", -350, 200, delay=20, callback=show_rules_lines)
    rules_pen.color("#1E90FF")

def show_rules_lines():
    rules = ["- The Arena is unstable. Walls shift, colors glitch, and light blinds.",
             "- Your paddle is your only defense. Keep the anomaly contained.",
             "- Each rebound destabilizes the system further — expect distortions.",
             "- Viruses may appear: shrinking paddles, chaotic angles, unknown anomalies.",
             "- The deeper you go, the stranger the code becomes.",
             "- Survive as long as you can before the system collapses."]
    rules_pen.color("#FFA500")
    
    def show_line(i=0):
        global skip_mode
        if skip_mode:
            return    
        if i < len(rules):
            type_text_persistent(rules_pen, rules[i], -490, 150 - i*50, delay=15, callback=lambda: show_line(i+1))
        else:
            bouton_x, bouton_y = 0, -200
            largeur, hauteur = 300, 60
            animate_gradient_button(bouton_x, bouton_y, largeur, hauteur)
            def check_click(x, y):
                if (bouton_x - largeur/2 <= x <= bouton_x + largeur/2 and bouton_y - hauteur/2 <= y <= bouton_y + hauteur/2):
                    start_game(x, y)
            win.onscreenclick(check_click)    
    show_line()



def skip_intro():
    global rules_started, skip_mode, cadre, limite_x, limite_y, boot_freeze, overlay
    skip_hint.clear()
    skip_mode = True
    rules_started = True
    boot_freeze = False
    title_pen.clear()
    rules_pen.clear()
    pen.clear()
    if overlay is not None:
        overlay.hideturtle()
        overlay.clear()
    win.bgcolor("#0b0c2a")
    
    dessiner_lignes()

    title_pen.goto(0, 300)
    title_pen.color("#FF00FF")
    title_pen.write("CYBER PONG", align="center", font=("Courier", 36, "bold"))
    rules_title = [">>> Cyber Pong Initialized"]
    rules_pen.color("#1E90FF")

    for i, line in enumerate(rules_title):
        rules_pen.goto(-350, 200 - i*30)
        rules_pen.write(line, align="left", font=("Courier", 16, "normal"))
    

    for i, line in enumerate(rules):
        rules_pen.goto(-490, 150 - i*50)
        rules_pen.write(line, align="left", font=("Courier", 16, "normal"))
    
    bouton_x, bouton_y = 0, -200
    largeur, hauteur = 300, 60
    animate_gradient_button(bouton_x, bouton_y, largeur, hauteur)

    def check_click(x, y):
        start_game(x, y)
    win.onscreenclick(check_click)
    
win.listen()
win.onkeypress(skip_intro, "Escape")




def draw_gradient_button(x, y, width, height, color):
    pen.clear()
    pen.penup()
    pen.goto(x - width/2, y - height/2)
    pen.pendown()
    pen.color(color)
    pen.begin_fill()
    for _ in range(2):
        pen.forward(width)
        pen.left(90)
        pen.forward(height)
        pen.left(90)
    pen.end_fill()
    pen.penup()
    pen.goto(x, y - 10)
    pen.color("black")
    pen.write("Cliquez pour commencer", align="center", font=("Arial", 16, "bold"))

def animate_gradient_button(x, y, width, height, times=20):
    colors = ["cyan", "magenta", "lime", "yellow", "orange"]

    def step(n):
        if n > 0 and not game_started:
            color = random.choice(colors)
            draw_gradient_button(x, y, width, height, color)
            win.ontimer(lambda: step(n-1), 300)
    step(times)

def continue_to_game(x=0, y=0):
    bouton_x, bouton_y =0, -200
    largeur, hauteur = 300, 60
    pen.clear()
    animate_gradient_button(bouton_x, bouton_y, largeur, hauteur)

    def check_click(x, y):
        if (bouton_x -largeur/2 <= x <= bouton_x + largeur/2 and bouton_y - hauteur/2 <= y <= bouton_y + hauteur/2):
            start_game(x, y)
    win.onscreenclick(check_click)

def start_game(x, y):
    global pen, game_started, start_time, current_music
    start_time = time.time()
    intro_music.stop()
    current_music = None
    play_music_for_level(niveau)
    pen.clear()
    title_pen.clear()
    rules_pen.clear()
    leftplayer.showturtle()
    rightplayer.showturtle()
    balle.showturtle()    
    game_started = True
    win.listen()
    win.getcanvas().bind("<B1-Motion>", follow_mouse)
    win.getcanvas().bind("<Button-1>", follow_mouse)

def play_music_for_level(level, debuff=None):
    global current_music
    if debuff is None:
        music_to_play = music_tracks["no_debuff"]
    else :
        music_to_play = music_tracks.get(debuff, music_tracks["no_debuff"])
    if current_music == music_to_play and pygame.mixer.get_busy():
        return
    if current_music:
        current_music.stop()
    current_music = music_to_play
    current_music.play(-1)

def afficher_debuffs():
    debuff_pen.clear()
    if not game_started:
         return
    base_x = limite_x - 20
    base_y = limite_y + 10
    actuel_index = (debuff_index - 1) % len(debuffs_possibles)
    suivant_index = debuff_index % len(debuffs_possibles)
    debuff_suivant = debuffs_possibles[suivant_index]
    label_suivant = debuff_label(debuff_suivant)
    debuff_pen.goto(base_x, base_y)
    debuff_pen.color("white")
    debuff_pen.goto(base_x - 210, base_y + 7)
    debuff_pen.write(f"{label_suivant}", align="right", font=("Arial", 9, "normal"))
    if rebonds_balle >= rebonds_par_niveau:
        debuff_actuel = debuffs_possibles[actuel_index]
        label_actuel = debuff_label(debuff_actuel)
        debuff_pen.goto(base_x - 200, base_y + 3 )
        debuff_pen.write(">>", align="left", font=("Arial", 14, "bold"))
        debuff_pen.goto(base_x - 170, base_y)
        debuff_pen.write(f"{label_actuel}", align="left", font=("Arial", 18, "bold"))

def afficher_score():
     score_pen.clear()
     score_pen.goto(-limite_x + 20, limite_y + 10)
     score_pen.write(f"Score : {score}", align="left", font=("Arial", 24, "bold"))

def flash_background(times=3):
    global flash_suspendu
    if flash_intense:
         flash_suspendu = True    
    original = win.bgcolor()
    for i in range(times):
        win.bgcolor(random.choice(colors))
        win.update()
        time.sleep(0.05)
    win.bgcolor(original)
    win.update()
    if flash_intense:
         flash_suspendu = False

def flash_background_continu():
    if flash_intense and not flash_suspendu:
        win.bgcolor(random.choice(colors))
        win.ontimer(flash_background_continu, 100)
    else:
        win.bgcolor("#0b0c2a")

def mini_shake(turtle_obj, amplitude=5, times=5):
    orig_x, orig_y = turtle_obj.xcor(), turtle_obj.ycor()
    for _ in range(times):
        turtle_obj.setx(orig_x + random.randint(-amplitude, amplitude))
        turtle_obj.sety(orig_y + random.randint(-amplitude, amplitude))
        time.sleep(0.02)
    turtle_obj.goto(orig_x, orig_y)

def create_firewall_wall_dynamic(level, base_rows=2, base_cols=4, brick_width=40, brick_height=20):
    rows = base_rows + level // 2
    cols = base_cols + level // 3
    bricks = []
    start_x = random.uniform(-limite_x + cols*brick_width/2 + 20, limite_x - cols*brick_width/2 - 20)
    start_y = random.uniform(-limite_y + rows*brick_height/2 + 20, limite_y - rows*brick_height/2 - 20)

    for i in range(rows):
        for j in range(cols):
            brick = turtle.Turtle()
            brick.speed(0)
            brick.shape("square")
            brick.color("#B22222")
            brick.fillcolor("#CD5C5C")
            brick.pensize(1)
            brick.penup()
            x = start_x + (j - cols/2 + 0.5) * brick_width
            y = start_y + (i - rows/2 + 0.5) * brick_height
            brick.goto(x, y)
            brick.shapesize(stretch_wid=brick_height/20, stretch_len=brick_width/20)
            bricks.append(brick)
    return bricks

def appliquer_niveau():
    global obstacle, obstacle_actif, firewall_size, balle, firewall_size, obstacle, obstacle_actif, leftplayer, rightplayer, taille_raquette, taille_balle, vitesse_bonus, flash_intense, shake_fort, angle_aleatoire, obstacle_actif, obstacle, niveau, debuff_index, flash_suspendu, lvl_up_music
    print(f"Niveau {niveau} atteint !")
    niveau_sound.play()
    lvl_up_music.play()
    taille_balle = 1
    balle.shapesize(stretch_wid=taille_balle, stretch_len=taille_balle)
    vitesse_bonus = 1.0
    flash_intense = False
    shake_fort = False
    angle_aleatoire = 0.0
    vitesse_base = 2.5
    balle.dx = vitesse_base if balle.dx > 0 else -vitesse_base
    balle.dy = vitesse_base if balle.dy > 0 else -vitesse_base

    if obstacle_actif and obstacle:
        obstacle_sound.play()
        for brick in obstacle:
            brick.hideturtle()
            obstacle = None
    obstacle_actif = False
    if flash_intense:
        flash_sound.play()
        flash_suspendu = True
    flash_background()
    win.bgcolor("#0b0c2a")
    win.update()
    flash_suspendu = False
    debuff = debuffs_possibles[debuff_index]
    debuff_index += 1
    if debuff_index >= len(debuffs_possibles):
         debuff_index = 0

    if debuff == "shrinking_virus":
            taille_raquette = taille_raquette / 1.3
            if taille_raquette < 1 :
                 taille_raquette = 1
            leftplayer.shapesize(stretch_wid=taille_raquette, stretch_len=1)
            rightplayer.shapesize(stretch_wid=taille_raquette, stretch_len=1)
    elif debuff == "hyper_worm":
            vitesse_bonus = vitesse_bonus * 1.5
            balle.dx *= vitesse_bonus
            balle.dy *= vitesse_bonus
    elif debuff == "crazy_virus":
            angle_aleatoire = 4
    elif debuff == "interference":
            shake_fort = True
    elif debuff == "trojan_distortion":
        taille_balle /= 1.2
        balle.shapesize(stretch_wid=taille_balle, stretch_len=taille_balle)
    if taille_balle < 0.2:
        taille_balle = 0.2
        balle.shapesize(stretch_wid=taille_balle, stretch_len=taille_balle)   
    elif debuff == "firewall_block":
        if not obstacle_actif:
            obstacle_actif = True
            obstacle = create_firewall_wall_dynamic(niveau)
    elif debuff == "critical_error":
            flash_intense = True
            flash_background_continu()    
    play_music_for_level(niveau, debuff)

def check_game_over():
    global game_started
    balle_r = 10 * balle.shapesize()[0]
    if balle.xcor() - balle_r > limite_x or balle.xcor() + balle_r < -limite_x:
        gameover_sound.play()
        game_started = False
        afficher_game_over()

def afficher_game_over():
    global game_started
    game_started = False
    pen.clear()
    title_pen.clear()
    debuff_pen.clear()
    score_pen.clear()
    if current_music:
        current_music.fadeout(500)    
    gameover_sound.play()
    title_pen.goto(0, 100)
    title_pen.color("red")
    title_pen.write(f"Game Over ! Score : {score}", align="center", font=("Arial", 30, "bold"))
    bouton_x, bouton_y = 0, -100
    largeur, hauteur = 250, 60
    glow_colors = ["cyan", "magenta", "lime", "yellow"]
    
    def draw_replay_button(color_border):
        pen.clear()
        pen.penup()
        pen.goto(bouton_x - largeur/2, bouton_y - hauteur/2)
        pen.pendown()
        pen.fillcolor("#0b0c2a")
        pen.pencolor(color_border)
        pen.pensize(5)
        pen.begin_fill()
        for _ in range(2):
            pen.forward(largeur)
            pen.left(90)
            pen.forward(hauteur)
            pen.left(90)
        pen.end_fill()
        pen.penup()
        pen.goto(bouton_x, bouton_y - 15)
        pen.color(color_border)
        pen.write("REPLAY", align="center", font=("Arial", 24, "bold"))

    def animate_glow(times=0):
        if game_started:
            pen.clear()
            return
        color = glow_colors[times % len(glow_colors)]
        draw_replay_button(color)
        win.ontimer(lambda: animate_glow(times+1), 400)
    animate_glow()
    win.onscreenclick(replay)

def replay(x, y):
    bouton_x, bouton_y = 0, -100
    largeur, hauteur = 250, 60
    if (bouton_x - largeur/2 <= x <= bouton_x + largeur/2 and bouton_y - hauteur/2 <= y <= bouton_y + hauteur/2):

        global debuff_index, current_music, rebonds, rebonds_balle, score, niveau
        global taille_raquette, taille_balle, vitesse_bonus, angle_aleatoire
        global shake_fort, flash_intense, flash_suspendu, obstacle_actif, obstacle
        global game_started
        debuff_index = 0
        rebonds = 1
        rebonds_balle = 0
        score = 0
        niveau = 1
        taille_raquette = 5
        leftplayer.shapesize(stretch_wid=taille_raquette, stretch_len=1)
        rightplayer.shapesize(stretch_wid=taille_raquette, stretch_len=1)
        taille_balle = 1
        balle.shapesize(stretch_wid=taille_balle, stretch_len=taille_balle)
        vitesse_bonus = 1.0
        balle.dx = 2.5
        balle.dy = 2.5
        angle_aleatoire = 0.0
        shake_fort = False
        flash_intense = False
        flash_suspendu = False
        if obstacle_actif and obstacle:
            for brick in obstacle:
                brick.hideturtle()
            obstacle = None
        obstacle_actif = False
        if current_music:
            current_music.stop()
        intro_music.stop()
        current_music = None
        play_music_for_level(niveau)
        balle.goto(0, 0)
        leftplayer.goto(-limite_x, 0)
        rightplayer.goto(limite_x, 0)
        leftplayer.showturtle()
        rightplayer.showturtle()
        balle.showturtle()
        pen.clear()
        title_pen.clear()
        debuff_pen.clear()
        win.bgpic("")
        game_started = True
        win.onscreenclick(None)
        win.getcanvas().bind("<B1-Motion>", follow_mouse)
        win.getcanvas().bind("<Button-1>", follow_mouse)

def update():
    global game_started, rebonds, rebonds_balle, touche_droite, touche_gauche, niveau, score, limite_x, limite_y
    width = win.window_width()
    height = win.window_height()
    limite_x = width / 2 - 50
    limite_y = height/2 - 50
    dessiner_lignes()
    leftplayer.setx(-limite_x)
    rightplayer.setx(limite_x)    
    if game_started:
         check_game_over()
    if mouse_x < 0:
        leftplayer.sety(mouse_y)
        if shake_fort:
            for _ in range(2):
                 leftplayer.sety(leftplayer.ycor() + random.randint(-5,5))
    else:
        rightplayer.sety(mouse_y)
        if shake_fort:
            for _ in range(2):
                 rightplayer.sety(rightplayer.ycor() + random.randint(-5, 5))                 
    if game_started:
        balle.setx(balle.xcor() + balle.dx)
        balle.sety(balle.ycor() + balle.dy)

        if obstacle_actif and obstacle:
            balle_r = 10 * balle.shapesize()[0]
            for brick in obstacle:
                bx, by = brick.xcor(), brick.ycor()
                br_w = 20 * brick.shapesize()[1]
                br_h = 20 * brick.shapesize()[0]
                if (bx - br_w/2 - balle_r < balle.xcor() < bx + br_w/2 + balle_r) and (by - br_h/2 - balle_r < balle.ycor() < by + br_h/2 + balle_r) :
                    dx_overlap = min(abs((bx - br_w/2) - (balle.xcor() + balle_r)), abs((bx + br_w/2) - (balle.xcor() - balle_r)))
                    dy_overlap = min(abs((by - br_h/2) - (balle.ycor() + balle_r)), abs((by + br_h/2) - (balle.ycor() - balle_r)))
                    if dx_overlap < dy_overlap:
                        balle.dx *= -1
                    else:
                        balle.dy *= -1
                    rebond_sound.play()
                    break
        if angle_aleatoire != 0:
            balle.setx(balle.xcor() + random.uniform(-angle_aleatoire/2, angle_aleatoire/2)) 
            balle.sety(balle.ycor() + random.uniform(-angle_aleatoire, angle_aleatoire)) 
    raquette_h = 20 * leftplayer.shapesize()[0]
    raquette_w = 20 * leftplayer.shapesize()[1]
    balle_r = 10 * balle.shapesize()[0]
    if (limite_x - raquette_w < balle.xcor() < limite_x) and (rightplayer.ycor() - raquette_h/2 < balle.ycor() < rightplayer.ycor() + raquette_h/2):
        if not touche_droite:
            balle.setx(limite_x - raquette_w)
            balle.dx *= -1
            rebonds += 1
            rebonds_balle += 1
            score += 1
            afficher_score()
            rightplayer.color(raquette_colors[rebonds % len(raquette_colors)])
            rebond_sound.play()
            if rebonds_balle % 3 == 0:
                balle.color(random.choice(colors))
                flash_background()
                if flash_intense:
                    flash_background_continu()
                mini_shake(balle, amplitude=10, times=5)
            touche_droite = True
    else:
        touche_droite = False
    if (-limite_x < balle.xcor() < -limite_x + raquette_w) and (leftplayer.ycor() - raquette_h/2 < balle.ycor() < leftplayer.ycor() + raquette_h/2):
        if not touche_gauche:
            balle.setx(-limite_x + raquette_w)
            balle.dx *= -1
            rebonds += 1
            rebonds_balle += 1
            score +=1
            leftplayer.color(raquette_colors[rebonds % len(raquette_colors)])
            rebond_sound.play()
            if rebonds_balle % 3 == 0:
                balle.color(random.choice(colors))
                flash_background()
                if flash_intense:
                    flash_background_continu()
                mini_shake(balle, amplitude=10, times=5)
            touche_gauche = True
    else:
        touche_gauche = False
    if rebonds_balle % rebonds_par_niveau == 0 and rebonds_balle // rebonds_par_niveau + 1 > niveau:
                niveau += 1
                appliquer_niveau()
    if balle.ycor() + balle_r >= limite_y:
        balle.sety(limite_y - balle_r)
        balle.dy *= -1
        mur_sound.play()
    if balle.ycor() - balle_r <= -limite_y:
        balle.sety(-limite_y + balle_r)
        balle.dy *= -1
        mur_sound.play()
    if game_started:
        elapsed = int(time.time() - start_time)
        minutes = elapsed // 60
        seconds = elapsed % 60
        chrono_text = f"{minutes:02d}:{seconds:02d}"
        chrono_pen.clear()
        chrono_pen.goto(0, limite_y + 8)
        chrono_pen.color("yellow")
        chrono_pen.write(chrono_text, align="center", font=("Arial", 24, "bold"))
    if game_started:
        afficher_score()
        afficher_debuffs()

    win.update()
    win.ontimer(update, 10)

intro_music.play(-1)
show_boot_sequence_part1(callback=hack_terminal)
#show_boot_sequence_part2()
#show_rules()
#hack_terminal()
update()
win.mainloop()