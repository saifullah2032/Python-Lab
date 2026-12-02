print('--List-Dict---')
emp = [
    {'name': 'giri',
     'age': 24,
     'dept': 'SALES'},
    {'name': 'Charan',
     'age': 42,
     'dept': 'IT'},
    {'name': 'jensen',
        'age': 53,
     'dept': 'AI'}
]
# print(emp)
emp.append({'name': 'rango',
            'age': 99,
            'dept': 'insurance'})
print(emp)
count = len(emp)

while count > 0:
    count -= 1
    print(emp[count]['name'])
count = len(emp)
print('------')
for i in range(count-1, -1, -1):
    print(emp[i]['name'])
print('------')
for i in range(-1, -5, -1):
    print(emp[i]['name'])
