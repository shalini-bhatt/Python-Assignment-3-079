t = (10, 20, 30, 40)

print("Original tuple:", t)

try:
    t[0] = 100
except TypeError:
    print("Tuple cannot be modified")

new_t = t + (50,)

print("Modified tuple:", new_t)