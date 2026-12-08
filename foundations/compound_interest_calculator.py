def get_positive_float(prompt):
    "Prompts the user until they enter a valid number >= 0."
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("Value cannot be less than zero.")
            else:
                return value
        except ValueError:
            print("Invalid input! Please enter a numeric value.")

while True:
    principal = get_positive_float("Enter the principal amount: ")
    rate = get_positive_float("Enter the annual interest rate (%): ")
    time = get_positive_float("Enter the time in years: ")

    total = principal * pow((1 + rate / 100), time)
    interest_earned = total - principal

    print(f"\nBalance after {time:g} year(s): ${total:,.2f}")
    print(f"Total interest earned: ${interest_earned:,.2f}\n")

    continue_calc = input("Want to calculate more? (y/n): ").strip().lower()
    if continue_calc != 'y':
        print("Thanks for using. See you later!")
        break