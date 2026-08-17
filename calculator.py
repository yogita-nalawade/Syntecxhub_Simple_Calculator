def calculate(num1, operator, num2):
    if operator == "+":
        return num1 + num2

    elif operator == "-":
        return num1 - num2

    elif operator == "*":
        return num1 * num2

    elif operator == "/":
        if num2 == 0:
            return "Error: Cannot divide by zero"
        return num1 / num2

    else:
        return "Error: Invalid operator"


def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def calculator():
    print("\n===== Simple Calculator =====")

    while True:
        print("\nMenu:")
        print("1. Calculate")
        print("2. Clear")
        print("3. Exit")

        choice = input("Enter your choice (1/2/3): ")

        if choice == "1":
            num1 = get_number("Enter first number: ")

            operator = input(
                "Enter operator (+, -, *, /): "
            ).strip()

            if operator not in ["+", "-", "*", "/"]:
                print("Error: Invalid operator")
                continue

            num2 = get_number("Enter second number: ")

            result = calculate(num1, operator, num2)

            print(f"\n{num1} {operator} {num2} = {result}")

        elif choice == "2":
            print("\nCalculator cleared.")

        elif choice == "3":
            print("\nThank you for using the calculator!")
            break

        else:
            print("Invalid choice. Please select 1, 2, or 3.")


calculator()