from turtle import Turtle, Screen
import random

is_race_on = False
screen = Screen()
screen.setup(width=500,height=600)
user_bet = screen.textinput(title="Make a bet", prompt="Chose a color, enter your color: ")
colors = ["red", "green", "blue", "yellow", "purple", "orange"]
y_position = [60,30,0,-30,-60,-90]
all_turtles = []


for i in range(0,6):
    new_turtle = Turtle(shape="turtle")
    new_turtle.color(colors[i])
    new_turtle.penup()
    new_turtle.goto(-230,y_position[i])
    all_turtles.append(new_turtle)
if user_bet:
    is_race_on = True

while is_race_on:
    for turtle in all_turtles:
        turtle.forward(random.randint(0,10))
        if turtle.xcor() > 230:
            is_race_on = False
            if user_bet == turtle.color():
                print("You won!")
            else:
                print("Your bet is wrong!")





# def move_forward():
#     new_turtle.forward(20)

# def move_backward():
#     raju.backward(20)

# def move_left():
#     raju.left(10)

# def move_right():
#     raju.right(10)

# def clear():
#     raju.clear()
#     raju.penup()
#     raju.home()
#     raju.pendown()
    










# screen.listen()
# screen.onkey(fun = move_forward, key= "w")
# screen.onkey(fun = move_backward, key= "s")
# screen.onkey(fun = move_left, key= "a")
# screen.onkey(fun = move_right, key= "d")
# screen.onkey(fun = clear, key= "c")


screen.exitonclick()
