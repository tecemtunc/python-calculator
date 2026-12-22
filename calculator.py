
def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return None
    return a / b


print("Welcome to Python Calculator!")

is_running = True

while is_running:

    print("\nChoose an operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Exponentiation")

    # Operation validation
    while True:
        operation = input("Enter your choice: ")

        if operation in ["1", "2", "3", "4", "5", "6"]:
            break
        else:
            print("Invalid operation! Please choose 1, 2, 3, 4, 5 or 6.")

    # Number validation
    while True:
        try:
            first_number = float(input("Enter the first number: "))
            second_number = float(input("Enter the second number: "))
            break

        except ValueError:
            print("Invalid input! Please enter numbers.")

    # Calculations
    if operation == "1":
        result = first_number + second_number
        print("Result:", result)

    elif operation == "2":
        result = first_number - second_number
        print("Result:", result)

    elif operation == "3":
        result = multiply(first_number, second_number)
        print("Result:", result)

    elif operation == "4":
        result = divide(first_number, second_number)

        if result is None:
            print("You cannot divide by zero!")
        else:
            print("Result:", result)

    elif operation == "5":
        if second_number == 0:
            print("You cannot calculate modulus with zero!")
        else:
            result = first_number % second_number
            print("Result:", result)

    elif operation == "6":
        result = first_number ** second_number
        print("Result:", result)

    # Continue calculation validation
    while True:
        answer = input("\nDo you want to calculate again? (yes/no): ").lower()

        if answer == "yes":
            break

        elif answer == "no":
            is_running = False
            break

        else:
            print("Invalid answer! Please enter yes or no.")

print("Calculator closed. Goodbye!")
