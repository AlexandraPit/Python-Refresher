# Integers
print("=== Integers ===")
x = 42
print(f"x = {x!r}, id(x) = {id(x)}")

y = x            # y references the same integer object as x
print(f"y = {y!r}, id(y) = {id(y)}")

# "Modify" x
x += 8           # creates a new int object; x is rebound
print(f"\nAfter x += 8:")
print(f"x = {x!r}, id(x) = {id(x)}")
print(f"y still = {y!r}, id(y) = {id(y)}")


# Floats
print("\n=== Floats ===")
a = 3.14
print(f"a = {a!r}, id(a) = {id(a)}")

b = a            # b references the same float object as a
print(f"b = {b!r}, id(b) = {id(b)}")

# "Modify" a
a *= 2           # creates a new float object; a is rebound
print(f"\nAfter a *= 2:")
print(f"a = {a!r}, id(a) = {id(a)}")
print(f"b still = {b!r}, id(b) = {id(b)}")
