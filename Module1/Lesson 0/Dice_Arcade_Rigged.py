import random

print("=" * 50)
print("   DICE SHOWDOWN — The Arcade Mystery")
print("=" * 50)
print()
print("MAX: Sam's been losing all night. Something's off.")
print("RAY: The cabinet keeps rolling 5s and 6s...")
print("MAX: We need someone to test it. You in?")
print()

player_name = input("Enter your name to join Max and Ray: ")
rounds = int(input("How many rounds will you challenge the cabinet? "))

print()
print(f"RAY: Alright {player_name}, let's see what this cabinet is hiding!")
print("-" * 50)

# Score trackers
player_score   = 0
cabinet_score  = 0
high_rolls     = 0


# Play each round
for round_num in range(1, rounds + 1):

    print(f"\nROUND {round_num} of {rounds}")
    input("MAX: Press Enter to roll your dice... ")

    player_roll = random.randint(1, 6)

 
    cabinet_roll = random.randint(1, 6)

    print(f"  {player_name} rolled  : {player_roll}")
    print(f"  Cabinet rolled : {cabinet_roll}")

    if player_roll > cabinet_roll:
        print(f"  RAY: Yes! {player_name} wins this round!")
        player_score += 1
    elif cabinet_roll > player_roll:
        print("  MAX: Cabinet wins... stay sharp.")
        cabinet_score += 1
    else:
        print("  RAY: A tie! Roll again next round.")

    print("-" * 50)

# Final scoreboard
print(f"\n{'[ FINAL SCOREBOARD ]':^50}")
print("=" * 50)
print(f"  {player_name:<22}: {player_score} wins")
print(f"  {'Cabinet':<22}: {cabinet_score} wins")
print(f"  {'Ties':<22}: {rounds - player_score - cabinet_score}")
print("=" * 50)



















# Rigged detection using percentage
high_roll_percent = (high_rolls / rounds) * 100
print(f"\nMAX: Cabinet rolled 5 or 6 in {high_rolls} out of {rounds} rounds — that's {high_roll_percent:.1f}%!")

if high_roll_percent >= 50:
    print("RAY: Over 50% high rolls. This cabinet is RIGGED, just like we suspected!")
else:
    print("RAY: Rolls looked fair this time. Maybe we were wrong about the cabinet.")


# Final winner
print()
if player_score > cabinet_score:
    print(f"MAX: {player_name} cracked it! You beat the rigged cabinet!")
elif cabinet_score > player_score:
    print(f"MAX: Cabinet won this time, {player_name}. The rig got you.")
else:
    print(f"RAY: A perfect draw, {player_name}. The mystery continues...")