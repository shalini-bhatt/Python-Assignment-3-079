list1 = [10, 20, 30, 40]

list2 = list1.copy()
list3 = list1

list2.append(50)
list3.append(60)

print("Original list:", list1)
print("Using copy():", list2)
print("Using direct assignment:", list3)