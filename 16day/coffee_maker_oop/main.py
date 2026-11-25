from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine



is_on = True
coffee_maker = CoffeeMaker()
resources = coffee_maker.__init__()
menu = Menu()
profit_count = MoneyMachine()
MENU = menu.__init__()






while is_on:
    user_input = input(f"What would you like? ({menu.get_items()}): ").lower()
    if user_input == "off":
        is_on = False
    elif user_input == "report":
        coffee_maker.report()
        profit_count.report()
    else:
        drink = menu.find_drink(user_input)
        print(drink)
        if coffee_maker.is_resource_sufficient(drink):
            payment = profit_count.process_coins()
            if profit_count.make_payment(payment):
                coffee_maker.make_coffee(drink)