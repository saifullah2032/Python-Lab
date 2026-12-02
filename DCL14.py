print('-------Range--------')
print(list(range(51, 81, 2)))
print(list(range(5, 26, 4)))
print(list(range(-5, -26, -4)))
# print(list(range(5.2,26.4,5.2))) only Int values are accepted
print('-----------For Loop-------')
greeting = 'Hello !! 👋🙋‍♂️'
fruits = ['Apple', 'Banana', 'cherry', 'orange']
for greet in fruits:
    print(greeting)
    print(f"Your Fruit is {greet}")
print('---------While - Loop----')
a = 1
while (a <= 6):
    print(a)
    a += 1
numbers = [2, 1, 5, 7, 8, 12, 24, 48, 9, 11]
n = 0
while (n < len(numbers)):
    if (numbers[n] % 2 == 0):
        print(numbers[n])
    n += 1
print('-----Break----------')
print('for')
for a in range(1, 11):
    print(a)
    a += 1
    if (a == 5):
        break
print('while')
a = 1
while (a <= 10):
    print(a)
    a += 1
    if (a == 5):
        break
print('-----Continue----------')
print('for')
for a in range(1, 11):
    if (a == 5):
        continue
    print(a)
    # a += 1

print("while can't use continue in here")  #
a = 1
# while (a <= 10):
#    if (a == 5):
#        continue
#    print(a)
#    a += 1
print('----Pass-----')
print('Does nothing')
print("------Exit Control loop-----")
c = True
d = 0
while c:
    print(d)
    d += 1
    if (d == 5):
        c = False
