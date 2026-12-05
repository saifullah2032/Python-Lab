print('-----Functions-----')


def Wish():  # without parameters with return
    state = input("Enter Your Wish: ")
    return state


print(f"Your Wish {Wish()} Has been Granted !!!! 👌👌")


def Sum(a, b):
    return (a+b)


def Sub(a, b):  # with parameters with return
    return (a-b)


def mul(a, b):  # with parameters without return
    print(f"The Multiplication of {a} X {b} = {a*b}")


def div(a, b):
    return (a % b)


a = int(input("Enter the value for a: "))
b = int(input("Enter the value for b: "))

print(f"The Sum of {a} + {b} = {Sum(a, b)}")

print(f"The Diff of {a} - {b} = {Sub(a, b)}")

mul(a, b)

print(f"The Division of {a} / {b} = {div(a, b)}")

# def login(user_id, password):
#     print("Login Succesful!!")
#     print(f"Welcome to home page {user_id}")


# user_id = input("Enter User_id:")
# password = input("Enter password:")
# login(user_id, password)

def book_ticket(quant, dest, age):
    print(
        f"You Have Sucessful booked {quant} tickets for {dest} of Age Group {age}")


quant = int(input("Enter no.of Tickets: "))
dest = input("Enter Your Destination: ")
age = int(input("Enter Age Group: "))
book_ticket(quant, dest, age)


def fun():
    print("Have fun")
    return 12
