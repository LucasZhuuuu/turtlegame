import turtle
import random

# --------------- Part 1, creating the screen ---------------------------------------------------------------- #

screen = turtle.Screen() # creating the screen
screen.title("Turtle Pet Simulator") # naming the simulation
screen.bgcolor("#104547") # setting the background of the screen to a certain colour
screen.addshape("gif.gif")

# --------------- Part 2, the pet ---------------------------------------------------------------------------- #

pet = turtle.Turtle()
pet.shape("turtle")
pet.color("#E6F6FC")
pet.penup() # this is so that the pen does not draw
pet.speed(0) # controls the speed

# --------------- Part 2a, the stats -------------------------------------------------------------------------- #

size = 0.5
hunger = 0.0 # if turtle doesnt eat in a while, the hunger will go up
health = 10 # as the hunger goes up, the health will also go down.
dance_energy = 0
age = 1

is_sleeping = False
# ---------------- Part 2b, text ----------------------------------------------------------------------------------#

text = turtle.Turtle()
text.hideturtle()
text.penup()
text.color("white")

text.goto(-200, 200)

text.write(f"Hunger: {hunger}")
# --------------- Part 3, moving the pet --------------------------------------------------------------------- #

def move_up():
    pet.setheading(90)


def move_left():
    pet.setheading(180)


def move_down():
    pet.setheading(270)

def move_right():
    pet.setheading(0)


screen.listen()
screen.onkey(move_up, "w")
screen.onkey(move_left, "a")
screen.onkey(move_down, "s")
screen.onkey(move_right, "d")

# ------------------------------------- Part 3a, food ------------------------------------------ #

# food = turtle.Turtle()
# food.color("#F5D6BA")
# food.shape("circle")
# food.penup()
# food.speed(0)



# ---------------------------------------- Part 3b, sleeping and waking up ------------------------------------- #
energy = 100
num_food = 5
foods = []

def food():
    for i in range(num_food):
        f = turtle.Turtle()
        f.shape("gif.gif")
        f.penup()
        f.speed(0)
        f.color("#F5D6BA")
        f.setheading(random.randint(0, 360))
        f.goto(
            random.randint(-330, 330),
            random.randint(-220, 220)
        )
        foods.append(f)
food()

def check_food():
    for food in foods:
        if pet.distance(food) < 20:
            x = random.randint(-200, 200)
            y = random.randint(-200, 200)
            food.goto(x, y)
            energy += 3


def nap():
    global is_sleeping
    is_sleeping = True

    pet.color("#D7C0D0")
    screen.bgcolor("#39393A")

    z = turtle.Turtle()
    z.hideturtle() # hides first because we only activate it when we sleep
    z.penup() 
    z.goto( 
        pet.xcor() + 20, pet.ycor() + 20, 
    ) # z goes to off-centre pet

    z.write("Zzzz...", font = ("Arial", 14, "bold"))

    def wake_up():
        global is_sleeping
        is_sleeping = False

        screen.bgcolor("#104547")
        pet.color("#E6F6FC")
        z.clear()

        dance_energy = 10

        while is_sleeping == False:
            pet.forward(0.75)
            check_food()
            energy -= 2
            screen.update()

    screen.ontimer(wake_up, 1200) # 2 seconds

screen.onkey(nap, "n")

# while is_sleeping == False:
#     pet.forward(0.75)

#     screen.update()

# ------------------------------ Part 4, food ----------------------------------------------------------- #

# num_food = 5
# foods = []

# def food():
#     for i in range(num_food):
#         f = turtle.Turtle()
#         f.shape("gif.gif")
#         f.penup()
#         f.speed(0)
#         f.color("#F5D6BA")
#         f.setheading(random.randint(0, 360))
#         f.goto(
#             random.randint(-330, 330),
#             random.randint(-220, 220)
#         )
#         foods.append(f)
# food()

# def check_food():
#     for food in foods:
#         if pet.distance(food) < 20:
#             x = random.randint(-200, 200)
#             y = random.randint(-200, 200)
#             food.goto(x, y)
# check_food()


        





turtle.done()
