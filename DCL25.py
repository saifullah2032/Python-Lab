print('---Decorator---')


def decorator(fn):  # higher order function
    def wrapper():  # no.of paras of wrapper = no.of paras of decorated fun
        print("Golden color paper choosed")  # it contains wraper logic
        fn()  # gift()
        print("Label added to gift")
    return wrapper  # get the decorated function back (MUST)


def gift():  # function to be decorated
    print("Gift is Watch.")


present = decorator(gift)  # manual decoration
present()

print('-----')


def login():
    print("Login Succesful")


def signup():
    print("Sign up succesful")


def register():
    print("Register succesful")


def decorator1(fn):
    def wrapper1():
        print("Function Start")
        fn()
        print("Function End")
        print('----')
    return wrapper1


login = decorator1(login)
login()

signup = decorator1(signup)
signup()

register = decorator1(register)
register()

print()
print('-----')


def decorator2(fn):  # higher order function
    def wrapper2():  # no.of paras of wrapper = no.of paras of decorated fun
        print("Choose a cake box")  # it contains wraper logic
        fn()  # gift()
        print("name added to cake")
    return wrapper2  # get the decorated function back (MUST)


def cake():  # function to be decorated
    print("Milk Cake selected.")


cake = decorator2(cake)  # manual decoration
cake()
print('-----')


def decorator3(s):
    def wrapper3(a, b):
        print(f"The value of a is {a}")
        print(f"The value of b is {b}")
        s(a, b)
    return wrapper3


def add(a, b):
    print(f"This is the result {a+b}")


add = decorator3(add)
add(5, 3)
