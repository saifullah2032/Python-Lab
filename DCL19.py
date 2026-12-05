print('------Functions------')


def Sum(a, b):  # function declaration
    return (a+b)  # function value retuning


def Sub(a, b):  # with parameters with return
    return (a-b)


def mul(a, b):  # with parameters without return
    print(f"The Multiplication of {a} X {b} = {a*b}")


a = int(input("Enter the value for a: "))
b = int(input("Enter the value for b: "))

print(f"The Sum of {a} + {b} = {Sum(a, b)}")

print(f"The Diff of {a} - {b} = {Sub(a, b)}")

mul(a, b)

print('----------')


def order():  # without parameters without return
    print("Start Ordering Food")  # function body
    while True:
        food = input("Enter Your Choice of Food (Q to quit): ").upper()
        if food == 'Q':
            break
        else:
            print(f"Your Ordered {food} is here.")
    print("Thanks For Visiting!")


order()  # function call/function execution
print('-----------')


def login():  # without parameters with return
    user_id = input("Enter User Id: ").capitalize()
    password = input("Enter Your Password: ").upper()
    return user_id, password


print(f"You Have Succesfully {login()} login")
print('-----------')
# used to get adress of the function
print(Sum)
print(Sub)
print(order)
print('-------------')
