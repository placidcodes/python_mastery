player1 = input("Rock, paper, or scissors?: ").lower()
player2 = input("Rock, paper, or scissors?: ").lower()
options = ("rock", "paper", "scissors")

if not (player1 in options and player2 in options):
    if player1 not in options:
        print("Error - Player 1's choice is invalid. Please choose between rock, paper, or scissors.")
    if player2 not in options:
        print("Error - Player 2's choice is invalid. Please choose between rock, paper, or scissors.")

elif player1 == player2:
    print("It is a tie!")
     
elif ((player1 == "rock" and player2 == "scissors") or 
      (player1 == "scissors" and player2 == "paper") or 
      (player1 == "paper" and player2 == "rock")):
    print(f"Player 1 wins! - {player1.capitalize()} beats {player2.capitalize()}.")
    
else:
    print(f"Player 2 wins! - {player2.capitalize()} beats {player1.capitalize()}.")

# else:
#     result = (options.index(player1) - options.index(player2)) % 3
#     if result == 1:
#         print(f'Player 1 wins! - {player1.capitalize()} beats {player2.capitalize()}.')

#     elif result == 2:
#         print(f'Player 2 wins! - {player2.capitalize()} beats {player1.capitalize()}.')

#     else:
#         print('It is a tie!')