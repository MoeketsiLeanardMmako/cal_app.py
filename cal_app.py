# Simple Calculator Application
# This application allows users to perform basic arithmetic operations and keeps a record of all calculations in a text file.

def calculate():
    # Get user input and perform calculation
    try:
        num1 = float(input("Enter first number: "))
        operator = input("Enter operator (+, -, *, /): ")
        num2 = float(input("Enter second number: "))

        # Validate operator

        if operator not in ["+", "-", "*", "/"]:
            print("Invalid operator.")
            return
        
        # Perform calculation based on the operator

        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            if num2 == 0:
                print("Error: Division by zero is not allowed.")
                return
            result = num1 / num2

            # Display result and save equation to file

        equation = f"{num1} {operator} {num2} = {result}"
        print("Result:", result)

        try:
            with open("equations.txt", "a") as file:
                file.write(equation + "\n")
        except Exception as e:
            print("Error writing to file:", e)

    except ValueError:
        print("Invalid input. Please enter numeric values.")
    except Exception as e:
        print("Unexpected error:", e)


def print_equations():
    # Print saved calculations
    try:
        with open("equations.txt", "r") as file:
            content = file.read()
            if content.strip() == "":
                print("No previous calculations found.")
            else:
                print("\nPrevious Calculations:")
                print(content)
    except FileNotFoundError:
        print("No previous calculations found (file does not exist).")
    except Exception as e:
        print("Error reading file:", e)


def main():
    # Main menu loop for the calculator application
    while True:
        print("\nSimple Calculator")
        print("1. Perform Calculation")
        print("2. Print Previous Calculations")
        print("3. Exit")

        choice = input("Choose an option (1/2/3): ")

        if choice == "1":
            calculate()
        elif choice == "2":
            print_equations()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()