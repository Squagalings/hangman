# import statements
import turtle
import random

# screen setup
screen = turtle.Screen()
screen.setup(width=800, height=800)
screen.bgcolor("white")
screen.title("Hangman")
t = turtle.Turtle()
t2 = turtle.Turtle()
t.pencolor("black")
t.pensize(4)
t.penup()
t.goto(-300, 300)
t.pendown()
t.setheading(90)
t.forward(40)
t.setheading(0)
t.forward(150)
t.setheading(270)
t.forward(300)
t.setheading(180)
t.forward(100)
t.setheading(0)
t.forward(100)
# t.pendown()
# t.penup()
# t.goto(200, 100)

# variables
word_list = [
    "rhythm",
    "absurd",
    "alliteration",
    "jazz",
    "fuzzy",
    "crochet",
    "bandwagon",
    "awkward",
    "blizzard",
    "sponge",
    "opponent",
    "supercalifragilisticexpialidocious",
    "frozen",
    "potpourri",
    "kayak",
    "memory",
    "reputation",
    "squidward",
    "gnome",
    "lynx",
    "whisper",
    "shoelace",
    "eggshell",
    "fabulous",
    "bagpipes",
    "balance",
    "flabbergasted",
    "carrots",
    "jukebox ",
    "cannonball",
    "extra",
    "dummy",
    "sephora",
    "even",
    "athena",
    "tiramisu",
    "gelato",
    "gryffindor",
    "hydroflask",
    "vacuum",
    "powder",
    "geronimo",
]
word = random.choice(word_list)

# make a window with a drawing of the hangman rope
t.forward(100)

# function for choosing from a list of preset words

# function for

# function for checking if the guessed letter is correct


# window settings
turtle.mainloop()
