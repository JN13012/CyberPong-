import turtle
import random

win = turtle.Screen()
win.title("CyberPong")
win.bgcolor("#0b0c2a")
win.setup(width=1000, height=700)
win.tracer(0)

pen = turtle.Turtle()
pen.hideturtle()

def start_screen():
    pen.clear()
    pen.penup()

    # Animation du titre avec changement de couleur
    colors = ["cyan", "magenta", "lime", "yellow"]
    title = "Bienvenue dans le Cyber Pong"
    
    for i in range(20):  # répéter l'animation
        pen.goto(0, 100)
        pen.color(random.choice(colors))
        pen.write(title, align="center", font=("Arial", 30, "bold"))
        win.update()
        pen.clear()
        turtle.time.sleep(0.2)
    
    # Affichage des règles progressivement
    rules = [
        "Règles : Accélération de la balle de 10% après chaque rebond",
        "Déplacez votre paddle avec la souris",
        "Cliquez n'importe où pour commencer"
    ]
    y = 50
    for rule in rules:
        pen.goto(0, y)
        pen.color("cyan")
        pen.write(rule, align="center", font=("Arial", 16, "normal"))
        y -= 50
        win.update()
        turtle.time.sleep(0.5)

    # Attente du clic pour démarrer
    win.onscreenclick(start_game)

def start_game(x, y):
    pen.clear()
    # Ici tu peux continuer avec l'initialisation du jeu
    print("Jeu commencé !")

start_screen()
win.mainloop()