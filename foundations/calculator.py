while True:
    try:
        num1 = float(input("Enter the 1st number: "))
        num2 = float(input("Enter the 2nd number: "))
    except ValueError:
        print("Invalid input! Please enter numeric values only.")
        continue

    operator = input("Enter an operator (+, -, /, *,  %): ").strip()

    if operator == '+':
        print("The addition of given two numbers is", num1 + num2)
    elif operator == '-':
        print("The substraction of given two numbers is", num1 - num2)
    elif operator == '/':
        if num2 == 0:
            print("Error: Cannot divide by zero!")
        else:
            print("The division of given two numbers is", num1 / num2)
    elif operator == '*':
        print("The multiplication of given two numbers is", num1 * num2)
    elif operator == '%':
            if num2 == 0:
                print("Error: Cannot find remainder when dividing by zero!")
            else:
                print("The remainder of given two numbers is", num1 % num2)

    else:
        print("Invalid operator!")

    continue_calc = input("Want to calculate more? (y/n): ").strip().lower()
    if continue_calc != 'y':
        print("Thanks for using the calculator. See you later!")
        break