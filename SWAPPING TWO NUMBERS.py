# ==========================================
# SWAPPING TWO NUMBERS USING 4 DIFFERENT WAYS
# (Without using a third variable)
# ==========================================


a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("\nBefore Swapping")
print("a =", a)
print("b =", b)


# ==========================================
# METHOD 1 : Using + and -
# ==========================================
x = a
y = b

x = x + y
y = x - y
x = x - y

print("\nMethod 1 : Using + and -")
print("a =", x)
print("b =", y)


# ==========================================
# METHOD 2 : Using * and /
# (Works only if both numbers are not 0)
# ==========================================
x = a
y = b

if x != 0 and y != 0:
    x = x * y
    y = x / y
    x = x / y

    print("\nMethod 2 : Using * and /")
    print("a =", int(x))
    print("b =", int(y))
else:
    print("\nMethod 2 : Cannot swap because one value is 0.")


# ==========================================
# METHOD 3 : Using Bitwise XOR (^)
# (Works only for integers)
# ==========================================
x = a
y = b

x = x ^ y
y = x ^ y
x = x ^ y

print("\nMethod 3 : Using Bitwise XOR")
print("a =", x)
print("b =", y)


# ==========================================
# METHOD 4 : Using Python Multiple Assignment
# (Best and easiest method in Python)
# ==========================================
x = a
y = b

x, y = y, x

print("\nMethod 4 : Using Multiple Assignment")
print("a =", x)
print("b =", y)