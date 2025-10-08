import turtle

# creating canvas
t = turtle.Screen()
t.bgcolor("lightgreen")
t.setup(400, 300)
t.title("Welcome to Turtle Window")

# turtle object creation
board = turtle.Turtle()

# creating a square
for i in range(4):
	board.forward(100)
	board.left(90)
	i = i+1
turtle.done()