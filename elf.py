import turtle

screen = turtle.Screen()
screen.title("Bald Snowman catches presents")
screen.setup(900, 600) # width, height
screen.bgcolor("#062D23")

elf = turtle.Turtle()
elf_img = "smallersnowman.gif"
elf.penup()
screen.register_shape(elf_img)
elf.shape(elf_img)
elf.goto(0, -240)

present = turtle.Turtle()
present_img = "gift 1.gif"
present.penup()
screen.register_shape(present_img)
present.shape(present_img)

fall_speed = 10

spark = turtle.Turtle()
spark.hideturtle()
spark.penup()
spark.color("white")

def sparkle(x, y):
    spark.clear()
    spark.goto(x, y)
    spark.dot(12)
    screen.ontimer()    
MOVE = 30

left_held = False
right_held = False

def move_left():
    elf.setx(elf.xcor() - MOVE)

def move_right():
    elf.setx(elf.xcor() + MOVE)

def left_down():
    global left_held
    left_held = True

def left_up():
    global left_held
    left_held = False

def right_down():
    global right_held
    right_held = True

def right_up():
    global right_held
    right_held = False

screen.listen()
screen.onkeypress(left_down, "a")
screen.onkeyrelease(left_up, "a")
screen.onkeypress(right_down, "d")
screen.onkeyrelease(right_up, "d")

speed = 0.2

while True:
    if left_held and not right_held:
        move_left()
    if right_held and not left_held:
        move_right()

    screen.update()


turtle.done()
