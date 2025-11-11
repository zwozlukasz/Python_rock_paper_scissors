import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

game_options = { 1: rock, 2: paper, 3: scissors, 4: "exit"}
user_choice = None
while True:
    user_choice = int(input("What do you choose? Type 1 for Rock, 2 for Paper or 3 for Scissors. Press 4 to close game.\n"))
    if user_choice not in game_options:
        continue
    if user_choice == 4:
        break
    bot_choice = random.randint(1, 3)

    game_results = {
        1: {
            1: f"You both chose Rock. It's a tie! Your choice {rock} vs bot choice{rock}",
            2: f"You lose! Bot chose Paper. Your choice {rock} vs bot choice{paper}",
            3: f"You win! Bot chose Scissors. Your choice {rock} vs bot choice {scissors}"
        },
        2: {
            1: f"You win! Bot chose Rock. Your choice {paper} vs bot choice {rock}",
            2: f"You both chose Paper. It's a tie!. Your choice {paper} vs bot choice {paper}",
            3: f"You lost! Bot chose Scissors. Your choice {paper} vs bot choice {scissors}"
        },
        3: {
            1: f"You lost! Bot chose Rock. Your choice {scissors} vs bot choice {rock}",
            2: f"You win bot chose Paper. Your choice {scissors} vs bot choice {paper}",
            3: f"You bot chose Rock. It's a tie!. Your choice {scissors} vs bot choice {scissors}"
        }
    }

    if user_choice != 4:
        print(f"Game results: {game_results[user_choice][bot_choice]}")

print("Thanks for playing!")


