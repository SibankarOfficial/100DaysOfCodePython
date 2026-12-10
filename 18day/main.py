import turtle as t
from random import Random
new_turtle = t.Turtle()
new_turtle.speed("fastest")
random = Random()
t.colormode(255)


def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    rgb = (r,g,b)
    return rgb

# colors = ["blue","red", "green", "orange", "salmon","pink","tomato", "maroon"]

# for i in range(20):
#     new_turtle.forward(5)
#     new_turtle.penup()
#     new_turtle.forward(5)
#     new_turtle.pendown()

# def shape(side):
#     new_turtle.pencolor(random.choice(colors))
#     angle = 360/side
#     for i in range(side):
#         new_turtle.forward(100)
#         new_turtle.right(angle)

# for i in range(3,11):
#     shape(i)
# new_turtle = Turtle()

# new_turtle.shape("turtle")

# new_turtle.forward(100)
# new_turtle.right(60)
# new_turtle.forward(100)
# new_turtle.right(30)
# new_turtle.forward(100)
# new_turtle.right(30)
# new_turtle.forward(100)
# new_turtle.right(60)
# new_turtle.forward(100)
# new_turtle.right(60)
# new_turtle.forward(100)
# new_turtle.right(30)
# new_turtle.forward(100)
# new_turtle.right(30)
# new_turtle.forward(100)

# directions = [0, 90, 180, 270]

# def random_walk(step):
#     for i in range(step):
#         new_turtle.pencolor(random_color())
#         new_turtle.forward(20)
#         direction = random.choice(directions)
#         new_turtle.right(direction)

# random_walk(100)

def spirograph():
    for i in range(100):
        new_turtle.circle(100)
        new_turtle.setheading(new_turtle.heading() + 10)
        
    
spirograph()



screen = t.Screen()
screen.exitonclick()
