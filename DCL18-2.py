import copy as cp
print('-----Copying------')
l1 = [10, 20, 30, [40, 50]]
print(f'L1: {l1}')
print('-------General-----')
l2 = l1  # (l1.copy() not this )  # assignin one variable to another
print(f'L2: {l2}')
l1.append(60)  # changes in one variable reflect to other
print(f"New L1:{l1}")
print(f"New L2:{l2}")
print('------Shallow-----')
l3 = [10, 20, 30, [40, 50]]
print(f"L3: {l3}")
# (l3.copy() this )  # creates a new outer conatiner object, but copies only references of elements
# Shallow copy is defined by using a method called copy from Copy module (not mandatory)
l4 = cp.copy(l3)
print(f'L4: {l4}')
l3.append(60)  # changes in outer doesn't effect the other
# changes in nested elements still affect both copies
l3[3].append(55)
print(f"New L3:{l3}")
print(f"New L4:{l4}")
print('------Deep-----')
l5 = [10, 20, 30, [40, 50]]
print(f"L5: {l5}")
# (cp.deepcopy() this ) creates a new container object and recursively copies all nested ele as well
# Deep copy is defined by using a method called deepcopy from Copy module (mandatory)
l6 = cp.deepcopy(l5)
print(f'L6: {l6}')
l5.append(60)  # changes in one don't affect the other
l5[3].append(55)
print(f"New L5:{l5}")
print(f"New L6:{l6}")
