# print('--------Nested-List---------')
# students = [['Amy', 35, 98], ['Ben', 23, 75], ['Chad', 21, 90]]
# for details in students:
#     print(f"Details of Students:")
#     for specific in details:
#         print(f"Name: {specific}")
#         print(f"Roll Number: {specific}")
#         print(f"Marks:{specific}")


# print('--------Nested-List---------')
# students = [['Amy', 35, 98], ['Ben', 23, 75], ['Chad', 21, 90]]
# for details in students:
#         print(f"Details of Students:")
#         print(f"Name: {details[0]}")
#         print(f"Roll Number: {details[1]}")
#         print(f"Marks:{details[2]}")

print("--------Nested-List---------")
students = [
    ["Amy", 35, 98],
    ["Ben", 23, 75],
    ["Chad", 21, 90],
]

count = len(students)
print("Details of Student:")
for i in range(count):
    if count > 0:
        count -= 1
        name, roll_number, marks = students[count]
        print(f"Name: {name}")
        print(f"Roll Number: {roll_number}")
        print(f"Marks: {marks}")
        print('-------------------')
    # print(f"Roll Number: {roll_number}")
    # print(f"Marks: {marks}")


# data = [
#     ["Amy", 35, 98],
#     ["Ben", 23, 75],
#     ["Chad", 21, 90],
# ]

# for row_number, row in enumerate(data, start=1):
#     print(f"List {row_number}:")
#     for field_number, value in enumerate(row, start=1):
#         print(f"  Element {field_number}: {value}")

print('---------Nested-Dictionary---------')

emp = {
    "emp1": {"name": "Alice", "age": 30, "dept": "HR"},
    "emp2": {"name": "Bob", "age": 25, "dept": "IT"},
    "emp3": {"name": "Charlie", "age": 55, "dept": "Finance"},
}
for emp_id, emp_info in emp.items():
    print(f"Emp_id : {emp_id}")
    # print(f"Emp_id : {}")
    # print(e)
    print(f"Emp_name: {emp_info["name"]}")
    print(f"Emp_Age: {emp_info["age"]}")
    print(f"Emp_dept: {emp_info["dept"]}")
    print('--------')

for e in emp:
    print(emp.get(e))
print('--------')
for m in emp:
    print(emp[m])
print('---------')
for emp_id, emp_info in emp.items():
    # print(f"Emp_id : {emp_id}")
    print(f"Emp_name: {emp_info["name"]}")
print('-----------')
for emp_info in emp.values():
    print(f"Emp_name: {emp_info['name']}")
print('-----------')
for i in emp:
    print(emp.get(i).get('name'))
print('-----------')
for i in emp:
    print(emp[i]['name'])
print('-----------')
for emp_id, emp_info in emp.items():
    # print(f"Emp_id : {emp_id}")
    if emp_info["age"] % 2 == 0:
        print(f"Emp_name: {emp_info['dept']}")
print('-----------')
for emp_info in emp.values():
    if emp_info["age"] % 2 == 0:
        print(f"Emp_name: {emp_info['dept']}")
print('-----------')
for i in emp:
    if emp[i]['age'] % 2 == 0:
        print(emp.get(i).get('dept'))
print('-----------')
for i in emp:
    if emp.get(i).get('age') % 2 == 0:
        print(emp[i]['dept'])
print('-----------')
# print(help(dict))

# rev = tuple(reversed(emp.items()))
# print(rev)
# print(type(emp.items()))
# print(type(rev))
# print(type(reversed(emp.items())))

print('-----------')
for emp_info in emp.values():
    if emp_info["age"] > 50:
        emp_info['pension'] = 20000
        print(f"Emp_info: {emp_info}")
        break
    print(emp_info)

din = {1: 25, 2: 50, 3: 32}
count1 = len(din)-1
print(count1)
for i in list(din.values()):
    print(i)
    # for j in range(count1, -1, -1):
