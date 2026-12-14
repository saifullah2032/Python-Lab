print('---Functions/args-----')


def order(hotel, cname, *starters, drink="water", **mains):
    print(f"Hotel Name:{hotel}")
    print(cname)
    print(starters)
    print(drink)
    print(mains)


order("Taj", "RK", "Nothing", "Something", drink="Pineapple Juice",
      rice="Chikken Biriyani", Cury="Chicken Chili", side_dish="Chicken Fry", Desrt="None")


print('----Types of Variables Based on Scope---')
a = 100  # Global
b = 200


def show():
    global a, b
    c = 110  # Local Variable Initialization
    print(f"Global in Function: {a}")
    print(f"Global in Function: {b}")
    print(f"Global in Function: {c}")
    a = a+50
    b = b+20
    c = c + 20  # Local variable modification
    print(f"Global in Function Modified: {a}")
    print(f"Global in Function Modified: {b}")
    print(f"Global in Function Modified: {c}")


show()
a = a-50
print(f"Global out Function: {a}")

print('-----------')
color = "Purple"
name = "Chrysanthamum"


def display(showname):
    print(f"{name} flowers which is {color} color was displayed during Anual {showname} Exhibition")


display("LalBagh")
print('---------')

value = 10


def increment():
    global value
    value = value + 1
    print(f"Value Incriment {value}")


increment()
