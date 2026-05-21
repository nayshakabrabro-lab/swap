# Program to swap 3 values

a = int(input("Enter first value: "))
b = int(input("Enter second value: "))
c = int(input("Enter third value: "))

print("Before swapping:")
print("a =", a)
print("b =", b)
print("c =", c)

# Swapping the values
a, b, c = c, a, b

print("After swapping:")
print("a =", a)
print("b =", b)
print("c =", c)