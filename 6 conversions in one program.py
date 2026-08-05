print("1. Decimal to Binary")
print("2. Decimal to Octal")
print("3. Decimal to Hexadecimal")
print("4. Binary to Decimal")
print("5. Octal to Decimal")
print("6. Hexadecimal to Decimal")

choice = int(input("Enter your choice: "))

if choice == 1:
    n = int(input("Enter Decimal Number: "))
    print("Binary =", bin(n)[2:])

elif choice == 2:
    n = int(input("Enter Decimal Number: "))
    print("Octal =", oct(n)[2:])

elif choice == 3:
    n = int(input("Enter Decimal Number: "))
    print("Hexadecimal =", hex(n)[2:])

elif choice == 4:
    n = input("Enter Binary Number: ")
    print("Decimal =", int(n, 2))

elif choice == 5:
    n = input("Enter Octal Number: ")
    print("Decimal =", int(n, 8))

elif choice == 6:
    n = input("Enter Hexadecimal Number: ")
    print("Decimal =", int(n, 16))

else:
    print("Invalid Choice")