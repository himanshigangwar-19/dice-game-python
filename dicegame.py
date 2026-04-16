import random
print("=== Dice Game ===")
player1 = input("Enter Player 1 name: ")
player2 = input("Enter Player 2 name: ")

score1 = 0
score2 = 0
# only three chances get
for i in range(1, 4):
    print(f"\n Round {i}")

    input(f"{player1} press Enter to roll dice...")
    roll1 = random.randint(1, 6)
    print(f"{player1} got: {roll1}")
    score1 += roll1

    input(f"{player2} press Enter to roll dice...")
    roll2 = random.randint(1, 6)
    print(f"{player2} got: {roll2}")
    score2 += roll2

print("\nFinal Scores")
print(f"{player1}: {score1}")
print(f"{player2}: {score2}")

if score1 > score2:
    print(f"{player1} wins!")
elif score2 > score1:
    print(f"{player2} wins!")
else:
    print("It's a tie!")