import random
print("Welcome to 2026 FIFA World Cup Manager Simulation!")
print("You are the manager of a national football team. Your goal is to lead your team to victory in the World Cup.")
print("=" * 50)

# Initialize team stats
morale = 50
strength = 80
injuries = 0

print("Current Team Stats:")
print(f"Morale: {morale}")
print(f"Strength: {strength}")
print(f"Injuries: {injuries}")

# Pre-tournament preparation
print("\nPre-tournament Preparation:")

for day in range(1, 4):
    print(f"\nDay {day} of 3:")

    if injuries >= 3:
        print("Too many injuries! The team must rest today.")
        morale -= 5
        continue

    print("What do you want to do today?")
    print("1. Conduct a training session")
    print("2. Play a friendly match")
    print("3. Rest and recover")

    choose = input("Enter your choice (1, 2, or 3): ")

    if choose == "1":
        print("Training session conducted. Strength and morale increase.")
        morale += 5
        injuries += 1
        strength += 10
    elif choose == "2":
        print("Friendly match played. Good for sharpness and morale.")
        strength += 8
        morale += 3
    elif choose == "3":
        print("Team rests and recovers.")
        if injuries > 0:
            injuries -= 1
        morale += 2
    else:
        pass  # future feature: handle invalid input

    print(f"Stats -> Morale: {morale}, Strength: {strength}, Injuries: {injuries}")

print("\nPre-tournament preparation completed!")
print("=" * 50)
# Group stages
print("Group stages")
print("Your team will play 3 matches. Top teams move to the knockout rounds.")

opponents = ["SouthAfrica", "Morrocco", "France"]
wins = 0
losses = 0

for match_number, opponent in enumerate(opponents, 1):
    print(f"Match {match_number}: Brazil vs {opponent}")
    print(f"Stats -> Morale: {morale}, Strength: {strength}, Injuries: {injuries}")

    if injuries >= 3:
        print("Too many injuries! The team cannot compete in this match.")
        result = 'loss'
        losses += 1
        morale -= 10
        continue

    print("Pick your tactic")
    print("1. Attack aggressively")
    print("2. Play defensively")
    print("3. Balanced play")

    tactic = input("Enter choice (1, 2, 3): ")

    if tactic == "1":
        print("You attacked aggressively!")
        chance = random.randint(1, 100)
        if chance <= (strength // 2):
            result = "win"
        else:
            result = "loss"
            injuries += 1

    elif tactic == "2":
        print("You played defensively!")
        chance = random.randint(1, 100)
        if chance <= (morale // 2):
            result = "draw"
        else:
            result = "loss"

    elif tactic == "3":
        print("You played a balanced game.")
        chance = random.randint(1, 100)
        if chance <= ((strength + morale) // 3):
            result = "win"
        else:
            result = "draw"

    else:
        pass  # future feature: handle invalid input
        result = "draw"

    if result == 'win':
        print(f'Result: Brazil beat {opponent}')
        wins += 1
        morale += 10
        strength += 3
    elif result == 'draw':
        print(f'Brazil drew with {opponent}')
        morale += 2
    elif result == 'loss':
        print(f'Brazil lost to {opponent}')
        losses += 1
        morale -= 8
        injuries += 1

    if losses >= 2:
        print('Brazil has been eliminated.')
        break

print('=' * 50)
print(f'Group stage results: {wins} wins, {losses} losses')
if losses < 2:
    print('Brazil qualifies for knockout stage.')
else:
    print('Brazil didn\'t qualify. Tournament closed.')

print(f'Final stats: Morale: {morale}, Strength: {strength}, Injuries: {injuries}')

# Only enter knockouts if the team qualified
if losses < 2:

    knockout_rounds = ["Round of 16", "Quarter-final", "Semi-final", "Final"]
    tournament_over = False

    for round_name in knockout_rounds:
        print(f"\n{'=' * 50}")
        print(f"{round_name.upper()}")
        print(f"Stats -> Morale: {morale}, Strength: {strength}, Injuries: {injuries}")

        # continue - injury crisis, forced to play without a tactic
        if injuries >= 5:
            print("Injury crisis! Team plays without a proper tactic.")
            result = "loss"
            morale -= 10
            print(f"Brazil lost. Eliminated in the {round_name}.")
            tournament_over = True
            break

        print("\nPick your tactic:")
        print("1. Attack aggressively")
        print("2. Play defensively")
        print("3. Balanced play")

        tactic = input("Enter your choice (1, 2, or 3): ")

        # Calculate result
        if tactic == "1":
            print("You attacked aggressively!")
            chance = random.randint(1, 100)
            if chance <= (strength // 2):
                result = "win"
            else:
                result = "loss"
                injuries += 1

        elif tactic == "2":
            print("You played defensively!")
            chance = random.randint(1, 100)
            if chance <= (morale // 2):
                result = "win"
            else:
                result = "loss"

        elif tactic == "3":
            print("You played a balanced game.")
            chance = random.randint(1, 100)
            if chance <= ((strength + morale) // 3):
                result = "win"
            else:
                result = "loss"

        else:
            pass  # future feature: handle invalid input
            result = "loss"

        # Apply result
        if result == "win":
            if round_name == "Final":
                print(f"\nBrazil WON the Final!")
                print("=" * 50)
                print("CONGRATULATIONS! YOU ARE THE 2026 FIFA WORLD CUP CHAMPIONS!")
                print("=" * 50)
                tournament_over = True
                break  # won the whole tournament - stop the loop
            else:
                print(f"Brazil won the {round_name}! Advancing to the next round.")
                morale += 10
                strength += 3

        elif result == "loss":
            print(f"Brazil lost. Eliminated in the {round_name}.")
            morale -= 10
            tournament_over = True
            break  # eliminated - stop the loop

    # Final summary
    print(f"\n{'=' * 50}")
    print("TOURNAMENT SUMMARY")
    print(f"Final Stats -> Morale: {morale}, Strength: {strength}, Injuries: {injuries}")