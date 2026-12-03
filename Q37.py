numbers = [10, 50, 30, 40, 20]

unique = list(set(numbers))
unique.sort()

if len(unique) >= 2:
    print("Second largest element:", unique[-2])
else:
    print("Second largest element does not exist")