print('-----Copying------')
l1 = [10, 20, 30, [40, 50]]
print(l1)
print('-------General-----')
l2 = l1  # assignin one variable to another
print(l2)
l1.append(60)  # changes in one variable reflect to other
print(f"New L1:{l1}")
print(f"New L2:{l2}")
