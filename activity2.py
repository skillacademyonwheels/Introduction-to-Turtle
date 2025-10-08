import turtle

# creating canvas
t = turtle.Screen()
t.bgcolor("lightgreen")
t.setup(400, 300)
t.title("Welcome to Turtle Window")

# turtle object creation
board = turtle.Turtle()

board.right(75)
board.forward(100)

for i in range(4):
    board.right(144)
    board.forward(100)
turtle.done()