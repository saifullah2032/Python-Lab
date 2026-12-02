print("-----------Nested-loops----------")
main_dish = ['Dosa', 'Puri', 'chapathi']
side_dish = ['Onion', 'gravy', 'curry']
for main in main_dish:
    for side in side_dish:
        print(f"{main} -> {side}")
print('-------------')
num_1 = [6, 7, 8]
num_2 = [5, 6, 7]
for num1 in num_1:
    for num2 in num_2:
        print(f"{num1} X {num2} = {num1*num2}")
    print()
