import turtle
import pandas


screen = turtle.Screen()
img = "blank_states_img.gif"
screen.addshape(img)
turtle.shape(img)
ans_state_list = []




data = pandas.read_csv("50_states.csv")
state_list = data.state.to_list()

while len(ans_state_list) < 50:
    answar_state = screen.textinput(title=f"{len(ans_state_list)} / 50 correct guess", prompt="write your state").title()
    
    
    if answar_state == "Exit":
        pending_states = [state for state in state_list if state not in ans_state_list]
        # for state in state_list:
        #     if state not in ans_state_list:
        #         pending_states.append(state)
        new_file = pandas.DataFrame(pending_states)
        new_file.to_csv("states_to_learn.csv")

        break
    

    

    if answar_state in state_list:
        ans_state_list.append(answar_state)
        t = turtle.Turtle()
        ans_row = data[data.state == answar_state]
        t.hideturtle()
        t.penup()
        t.goto(ans_row.x.item(),ans_row.y.item())
        t.write(answar_state)





screen.exitonclick()









