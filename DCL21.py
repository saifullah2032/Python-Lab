print('----Packing------')
l = [10, 20, 30, 40, 50, 60, 70]
*l1, l2 = l
print(l)
print(l1)
print(l2)
print('----Types of arguments----')


def register(name, age, mailid, phone, loc, height):
    print(f"{name},{age},{mailid},{phone},{loc},{height}")


register(height=5.2, age=22, mailid='idk@gmail.com',
         name='idk', loc='wth', phone=7894563210)


def dream(a, b, *args):
    print(args)
    print(a)
    print(b)


dream(1, 2, 3, "Four", 5, 6, 7)
