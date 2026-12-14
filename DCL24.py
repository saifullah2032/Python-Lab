print('---Enclosed-variable----')
# inside a function and outside the function like sandwich between nested fun

g = 500


def f1():
    # global g
    a = 10
    print(f"Outer a {a}")
    print('-----')

    def f2():
        nonlocal a
        global g
        print(f"Inner a {a}")
        print(f"Inner a modified {a+5},{g+50}")
    return f2
    # f2()


f1()()

print('---')
f4 = f1()  # function alias and calling 2nd function as well
f4()
print('-------')


def f3(a):
    print(f"The new function recived is f2 {a}")
    a()()


f3(f1)

print('--Clouser--')


def counter():
    count = 0

    def increment():
        nonlocal count
        count += 1
        print(count)
    # increment()
    # increment()
    # increment()
    return increment


c = counter()
c()
c()
c()
