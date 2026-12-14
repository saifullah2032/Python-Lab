l = str([1, 2, [3, 4, [5, 6], 7], 8])
l = l.replace(" ", "").split()

print(l)
# print(l[2][2][1])

# for i in l:
#     for j in l[i]:
#         for k in l[i][j]:
#             if k == 6:
#                 print("Found")
l1 = {1: [1, 2, 3, {"a": 50, "b": 30}], 2: 20}
l2 = l1.get(1)
print(l2[3]['b'])
l3 = "This is Dheecoding lab"
print(l3[::-1])
# l4 = list(l3)
# l4.reverse()
# l5 = str(l4).replace(",", "")
# print(l5)
l4 = "This is an apple Fruit"
l4 = l4.split(" ")
l5 = []
for i in l4:
    if i[0].lower() in ('a', 'e', 'i', 'o', 'u'):
        j = i[::-1]
        l5.append(j)
    else:
        l5.append(i)
l6 = (" ").join(l5)
print(l6)
s = [1, 2, 3, 4, 5, 6]
s1 = []
for i in s:
    if i % 2 == 0:
        j = pow(i, 2)
        s1.append(j)
    elif i % 5 == 0:
        j = j+j
        s1.append(j)
    elif i % 2 != 0:
        j = pow(i, 3)
        s1.append(j)
    else:
        s1.append(i)
print(s1)

v = "This is banglore BTM"
v = v.split(" ")
print(v)
x = 1
v1 = {}
for i in v:
    v1[x] = len(i)
    x += 1
print(v1)

c = [1, 1.1, True, 50, 80, False, 50.1]
print(c)
d = {}
int1 = []
fl1 = []
b1 = []
for i in c:
    if type(i) == type(int()):
        int1.append(i)
        d['int'] = int1
    elif type(i) == type(float()):
        fl1.append(i)
        d['Float'] = fl1
    elif type(i) == type(bool()):
        b1.append(i)
        d['bool'] = b1
print(d)

citizen = {
    1: {"name": "Madhu",
        "age": 25,
        "state": "Karnataka"},
    2: {"name": "Priya",
        "age": 18,
        "state": "Karnataka"},
    3: {"name": "Priya",
        "age": 20,
        "state": "Kerala"}
}
