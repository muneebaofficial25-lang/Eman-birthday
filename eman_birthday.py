
import turtle
import random
import math

# Screen
screen = turtle.Screen()
screen.setup(1000, 750)
screen.bgcolor("#160027")
screen.title("Eman's Magical Birthday Surprise")
screen.tracer(0)

# Drawing tools
pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)

message_pen = turtle.Turtle()
message_pen.hideturtle()
message_pen.speed(0)

firework_pen = turtle.Turtle()
firework_pen.hideturtle()
firework_pen.speed(0)

colors = [
    "#ff4fa3", "#ffd700", "#00e5ff",
    "#a970ff", "#ff7043", "#65ffb8"
]

messages = [
    ("A little surprise for you!", "You are truly special, Eman! 💗"),
    ("You make life beautiful!", "Never stop smiling and shining! ✨"),
    ("A wish for you!", "May all your dreams come true! 🌸"),
    ("You deserve happiness!", "May your days be full of magic! 💕"),
    ("One more little secret...", "You are the sweetest sister ever! 🥰"),
    ("THE BIGGEST SURPRISE!", "HAPPY BIRTHDAY EMAN! 🎂")
]

balloons = []
clicked = 0

def write(text, x, y, size, color):
    pen.penup()
    pen.goto(x, y)
    pen.color(color)
    pen.write(text, align="center",
              font=("Arial", size, "bold"))

def show_message(title, subtitle):
    message_pen.clear()

    message_pen.penup()
    message_pen.goto(0, 100)
    message_pen.color("#ffd700")
    message_pen.write(
        title,
        align="center",
        font=("Arial", 25, "bold")
    )

    message_pen.goto(0, 55)
    message_pen.color("#ffffff")
    message_pen.write(
        subtitle,
        align="center",
        font=("Arial", 17, "normal")
    )

    screen.update()

# Background stars
for i in range(100):
    pen.penup()
    pen.goto(
        random.randint(-480, 480),
        random.randint(-350, 350)
    )
    pen.dot(random.randint(2, 5), "white")

# Main heading
write("WELCOME TO EMAN'S MAGICAL WORLD", 0, 290,
      24, "#ffd700")

write("CLICK ANY BALLOON TO OPEN YOUR SURPRISE!",
      0, 245, 17, "#ff8ac5")

show_message("Something special is waiting...",
             "Choose a balloon and discover your surprise 💖")

# Balloon strings
positions = [
    (-360, 80), (-215, -20), (-70, 90),
    (80, -20), (225, 90), (365, -20)
]

for x, y in positions:
    pen.penup()
    pen.goto(x, y - 20)
    pen.color("#ffffff")
    pen.pendown()
    pen.goto(x, y - 95)
    pen.penup()

# Balloon click function
def balloon_clicked(balloon):
    global clicked

    if not balloon.isvisible():
        return

    balloon.hideturtle()

    title, subtitle = messages[clicked]

    clicked += 1

    show_message(title, subtitle)

    if clicked == 6:
        screen.ontimer(final_surprise, 1800)

    screen.update()

# Create clickable balloons
for i, (x, y) in enumerate(positions):

    balloon = turtle.Turtle()
    balloon.shape("circle")
    balloon.shapesize(2.2, 1.5)
    balloon.color(colors[i])
    balloon.penup()
    balloon.goto(x, y)

    balloon.onclick(
        lambda a, b, obj=balloon: balloon_clicked(obj)
    )

    balloons.append(balloon)

# Final cake drawing
def rectangle(x, y, width, height, color):
    pen.penup()
    pen.goto(x, y)
    pen.color(color)
    pen.begin_fill()

    for _ in range(2):
        pen.forward(width)
        pen.left(90)
        pen.forward(height)
        pen.left(90)

    pen.end_fill()

def final_surprise():
    pen.clear()
    message_pen.clear()

    # Heading
    write("HAPPY BIRTHDAY EMAN!", 0, 280,
          35, "#ffd700")

    write("YOU ARE A BEAUTIFUL BLESSING ❤️",
          0, 235, 18, "#ff80c0")

    # Cake
    rectangle(-150, -190, 300, 65, "#ff4fa3")
    rectangle(-125, -125, 250, 55, "#ffd6e8")
    rectangle(-95, -70, 190, 55, "#ffd700")

    # Cake cream dots
    for x in range(-120, 130, 30):
        pen.penup()
        pen.goto(x, -160)
        pen.dot(10, "white")

    # Candles
    for x in [-55, 0, 55]:
        rectangle(x-5, -15, 10, 40, "#00e5ff")
        pen.penup()
        pen.goto(x, 30)
        pen.dot(17, "#ff8c00")
        pen.goto(x, 35)
        pen.dot(9, "#ffff00")

    write("May your life sparkle forever!", 0, -250,
          20, "#ffffff")

    write("Lots of love, Eman! 💕", 0, -290,
          18, "#ff80c0")

    screen.update()
    fireworks()

# Fireworks animation
def fireworks():
    firework_pen.clear()

    for i in range(7):
        x = random.randint(-420, 420)
        y = random.randint(80, 330)
        color = random.choice(colors)

        for angle in range(0, 360, 30):
            fx = x + math.cos(math.radians(angle)) * random.randint(25, 65)
            fy = y + math.sin(math.radians(angle)) * random.randint(25, 65)

            firework_pen.penup()
            firework_pen.goto(fx, fy)
            firework_pen.dot(random.randint(4, 9), color)

    screen.update()
    screen.ontimer(fireworks, 500)

screen.update()
screen.mainloop()
