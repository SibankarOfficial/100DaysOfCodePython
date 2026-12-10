# import colorgram
import turtle as t_module
import random
t_module.colormode(255)
# colors = colorgram.extract("image.jpg", 10)
# color_bank = []

# for color in colors:
#     r = color.rgb.r
#     g = color.rgb.g
#     b = color.rgb.b
#     new_color = (r,g,b)
#     color_bank.append(new_color)



# print(color_bank)



color_list = [(245, 239, 230), (251, 226, 233), (46, 92, 144), (243, 250, 245), (170, 13, 26), (34, 44, 62), (141, 80, 44), (228, 154, 7), (161, 57, 88), (211, 162, 101)]
raju = t_module.Turtle()
raju.speed("fastest")
raju.penup()
raju.hideturtle()
raju.setheading(225)
raju.forward(300)
raju.setheading(0)

total_dots = 100

for dot_count in range(1, total_dots + 1):
    raju.dot(20, random.choice(color_list))
    raju.forward(50)

    if dot_count % 10 == 0:
        raju.left(90)
        raju.forward(50)
        raju.left(90)
        raju.forward(500)
        raju.setheading(0)





screen = t_module.Screen()
screen.exitonclick()