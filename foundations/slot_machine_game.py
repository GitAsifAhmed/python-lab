import random
import time

MAX_LINES = 3
MAX_BET = 100
MIN_BET = 1

ROWS = 3
COLS = 3

symbol_count = {
    'A': 2,
    'B': 4,
    'C': 6,
    'D': 8
}

symbol_value = {
    'A': 5,
    'B': 4,
    'C': 3,
    'D': 2
}


def show_paytable():
    print("\n=== PYTHON SLOT MACHINE ===")
    print("Paytable (match 3 across a row):")
    for symbol, value in symbol_value.items():
        print(f"  {symbol} | {symbol} | {symbol}  ->  {value}x bet per line")
    print("=" * 27 + "\n")


def check_winnings(columns, lines, bet, values):
    winnings = 0
    winning_lines = []
    for line in range(lines):
        symbol = columns[0][line]
        for column in columns:
            symbol_to_check = column[line]
            if symbol != symbol_to_check:
                break
        else:
            winnings += values[symbol] * bet
            winning_lines.append(line + 1)
    return winnings, winning_lines


def machine_spin(rows, cols, symbols):
    all_symbols = []
    for symbol, count in symbols.items():
        for _ in range(count):
            all_symbols.append(symbol)

    columns = []
    for col in range(cols):
        column = []
        current_symbols = all_symbols[:]
        for row in range(rows):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)

        columns.append(column)
    return columns


def print_slot_machine(columns):
    print("-----------")
    for row in range(len(columns[0])):
        for i, column in enumerate(columns):
            if i != len(columns) - 1:
                print(column[row], end=" | ")
            else:
                print(column[row], end="")
        print()
    print("-----------")


def animate_spin():
    print("Spinning...", end="", flush=True)
    for _ in range(3):
        time.sleep(0.3)
        print(".", end="", flush=True)
    print("\n")


def deposit():
    while True:
        amount = input("What would you like to deposit?: $").strip()
        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                break
            else:
                print("Amount must be greater than 0.")
        else:
            print("Please enter a valid number.")
    return amount


def get_number_of_lines(balance):
    max_affordable_lines = min(MAX_LINES, balance)
    while True:
        lines = input(f"Enter the number of lines to bet on (1-{max_affordable_lines}): ").strip()
        if lines.isdigit():
            lines = int(lines)
            if 1 <= lines <= max_affordable_lines:
                break
            else:
                print(f"Enter a valid number of lines between 1 and {max_affordable_lines}.")
        else:
            print("Please enter a valid number.")
    return lines


def get_bet():
    while True:
        amount = input(f"What would you like to bet per line? (${MIN_BET}-${MAX_BET}): $").strip()
        if amount.isdigit():
            amount = int(amount)
            if MIN_BET <= amount <= MAX_BET:
                break
            else:
                print(f"Amount must be between ${MIN_BET} and ${MAX_BET}.")
        else:
            print("Please enter a valid number.")
    return amount


def spin(balance):
    lines = get_number_of_lines(balance)

    while True:
        bet = get_bet()
        total_bet = bet * lines

        if total_bet > balance:
            print(f"You do not have enough to bet that amount. Your current balance is ${balance}.")
        else:
            break

    line_word = "line" if lines == 1 else "lines"
    print(f"\nYou are betting ${bet} on {lines} {line_word}. Total bet: ${total_bet}")

    animate_spin()

    slots = machine_spin(ROWS, COLS, symbol_count)
    print_slot_machine(slots)

    winnings, winning_lines = check_winnings(slots, lines, bet, symbol_value)

    if winnings > 0:
        print(f"You won ${winnings}!")
        print("Winning lines:", *winning_lines)
    else:
        print(f"You won $0. No winning lines this time.")

    return winnings - total_bet


def main():
    show_paytable()
    balance = deposit()
    starting_balance = balance
    total_spins = 0
    total_wins = 0

    while True:
        print(f"\nCurrent balance: ${balance}")
        if balance == 0:
            print("You're out of money!")
            refill = input("Would you like to deposit more? (y/n): ").strip().lower()
            if refill == 'y':
                added = deposit()
                balance += added
                starting_balance += added
                continue
            else:
                break

        answer = input("Press Enter to spin (or 'q' to quit): ").strip().lower()
        if answer == 'q':
            break

        net_change = spin(balance)
        balance += net_change
        total_spins += 1
        if net_change > 0:
            total_wins += 1

    net_total = balance - starting_balance
    sign = "+" if net_total >= 0 else "-"
    print("\n=== SESSION SUMMARY ===")
    print(f"Total spins:   {total_spins}")
    print(f"Winning spins: {total_wins}")
    print(f"Net result:    {sign}${abs(net_total)}")
    print(f"Final balance: ${balance}")
    print("Thanks for playing!")


if __name__ == "__main__":
    main()