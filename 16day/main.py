# from turtle import Turtle, Screen

# raju = Turtle()
# raju.shape("turtle")
# raju.color("red")

# def make_square(turtle):
#     for steps in range(4):
#         turtle.forward(100)
#         turtle.right(90)
# make_square(raju)
    
# my_screen = Screen()
# my_screen.exitonclick()
# print(my_screen.canvheight)

# from prettytable import PrettyTable

# table = PrettyTable()
# table.add_column("sl",["1","2","3"])
# table.add_column("name",["raju","siba","radha"])
# table.add_column("sex",["male","male","female"])
# print(table)








# import random

# secret_number = random.randint(1, 10)
# attempts = 3
# is_game_over = False

# def guessing_game():
#     global attempts, is_game_over
    
#     while attempts > 0 and not is_game_over:
#         guess = int(input("Guess a number: "))
#         attempts -= 1

#         if guess == secret_number:
#              is_game_over = True
#              print("You win")
#         elif guess > secret_number:
#             print ("Too High")
#         elif guess < secret_number:
#             print("Too Low")

#     if attempts == 0 and guess != secret_number:
#         print("game over")

# guessing_game()


# 1. Check Balance
# 2. Deposit Money
# 3. Withdraw Money
# 4. Exit


starting_balance = 1000


is_exit = False
def check_bal(starting_balance):
    return starting_balance

def deposit_bal(prev_bal):
    amount = int(input("How much amount you want to deposit? "))
    prev_bal += amount
    print("Your amount has been successfully deposited.")
    return prev_bal 

def withdraw_bal(prev_bal):
    amount = int(input("How much amount you want to wothdraw? "))
    prev_bal = int(prev_bal)
    if prev_bal >= amount:
        prev_bal -= amount
        print("Your amount has been successfully withdrawn.")
        return prev_bal 
    else:
        print("Sorry, you dont have enough balance.")
        return prev_bal




while not is_exit:
    user_input = input("Menu:\n1. Check Balance\n2. Deposit Money\n3. Withdraw Money\n4. Exit\nType 'balance','deposit','withdraw','exit' ").lower()
    if user_input == "balance":
        print(check_bal(starting_balance))
    elif user_input == "deposit":
        starting_balance = deposit_bal(starting_balance)
    elif user_input == "withdraw":
        starting_balance = withdraw_bal(starting_balance)
        
    elif user_input == "exit":
        is_exit  = True
    





























