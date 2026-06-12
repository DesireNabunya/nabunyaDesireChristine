def get_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            print("Must be greater than 0.")
        except ValueError:
            print("Enter a valid number.")

def get_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Must be at least 1.")
        except ValueError:
            print("Enter a valid integer.")

def choose_tip():
    print("\nTip options: 1) 10%  2) 15%  3) 20%  4) Custom")
    presets = {"1": 10.0, "2": 15.0, "3": 20.0}
    while True:
        choice = input("Choose (1-4): ")
        if choice in presets:
            return presets[choice]
        if choice == "4":
            return get_float("Enter custom tip %: ")
        print("Choose 1, 2, 3, or 4.")

def main():
    bill    = get_float("Bill amount: $")
    tip_pct = choose_tip()
    people  = get_int("Number of people: ")

    tip        = bill * (tip_pct / 100)
    total      = bill + tip
    per_person = total / people

    print(f"""
--- Bill Split ---
Subtotal : ${bill:.2f}
Tip ({tip_pct}%): ${tip:.2f}
Total    : ${total:.2f}
People   : {people}
Each pays: ${per_person:.2f}
""")

main()