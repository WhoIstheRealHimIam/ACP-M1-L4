from colorama import Fore, Style
import random

print(Fore.CYAN + "Welcome to rock,paper, scissors!" + Style.RESET_ALL)

choices = ["rock", "paper", "scissors"]

while True:
    player = input(Fore.YELLOW + "\nType rock paper or scissors. " + Style.RESET_ALL).lower()
    computer = random.choice(choices)

    print(Fore.MAGENTA + f"Computer chose: {computer}" + Style.RESET_ALL)

    if player == computer:
        print(Fore.BLUE + "Its a tie!" + Style.RESET_ALL)
    elif (player == "rock" and computer == "scissors") or \
         (player == "paper" and computer == "rock") or \
         (player == "scissors" and computer == "paper"):
        print(Fore.GREEN + "You win! " + Style.RESET_ALL)
    elif player in choices:
        print(Fore.RED + "You lose! " + Style.RESET_ALL)
    else:
        print(Fore.RED + "invalid choice." + Style.RESET_ALL)

    play_again = input(Fore.CYAN + "\nDo you want to play again?(yes/no) " + Style.RESET_ALL).lower()
    if play_again != "yes":
        print(Fore.RED + "\nThanks for playing! 👋" + Style.RESET_ALL)
        break
