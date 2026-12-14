print('---Function aliasing')


def display():
    print("Hello World !!!")


show = display  # Function Aliasing

print(display is show)

display()

show()

print('--function as arg-----')


def zmt():  # call back
    print("Zomatao")


def swig():
    print("Swiggy")


def fd(app):  # higher order
    app()


fd(swig)  # aliasing
fd(zmt)

print('-----Nested--Function-----')


def f1():
    x = 1
    print(f"Outer X value {x}")

    def f2():
        x = 2
        print(f"Inner X value {x}")
    f2()
    f2()
    f2()


f1()
