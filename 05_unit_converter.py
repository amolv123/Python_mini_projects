# Unit Converter
print("1. Kilometres to miles")
print("2. Miles to kilometres")
print("3. Celsius to Fahrenheit")
print("4. Fahrenheit to Celsius")

choice = input("Choose conversion (1-4): ")
value = float(input("Enter value: "))

if choice == "1":
    print("Miles:", value * 0.621371)
elif choice == "2":
    print("Kilometres:", value / 0.621371)
elif choice == "3":
    print("Fahrenheit:", (value * 9 / 5) + 32)
elif choice == "4":
    print("Celsius:", (value - 32) * 5 / 9)
else:
    print("Invalid choice")
