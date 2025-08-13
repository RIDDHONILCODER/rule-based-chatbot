import colorama
from colorama import Fore
import random

# Destination & joke data
destinations = {
    "beaches": ["Bali", "Maldives", "Phuket"],
    "mountains": ["Swiss Alps", "Rocky Mountains", "Himalayas"],
    "cities": ["Tokyo", "Paris", "New York"]
}

def recommend():
    print(Fore.CYAN + "TravelBot: beaches, mountains, or cities?")
    preference = input(Fore.YELLOW + "You: ")
    if preference in destinations:
        suggestion=random.choice(destinations[preference])
        print(Fore.GREEN + f"TravelBot: How about {suggestion}?")
        print(Fore.CYAN + "TravelBot: Do you like it? (yes/no)")
        answer = input(Fore.YELLOW + "You: ").lower()
        if answer=='yes':
            print(Fore.GREEN + f"TravelBot: Awesome! Enjoy {suggestion}!")
        elif answer=='no':
            print(Fore.RED + "TravelBot: Let's try another.")
            recommend()
        else:
            print(Fore.RED + "TravelBot: Invalid choice , try again")
            recommend()
def showhelp():
    print(Fore.MAGENTA + "\nI can:")
    print(Fore.GREEN + "- Suggest travel spots (say 'recommendation')")
    print(Fore.GREEN + "- Offer packing tips (say 'packing')")
    print(Fore.CYAN + "Type 'exit' or 'bye' to end.\n")

def startchat():
    print(f"{Fore.GREEN}Welcome to my chat bot")
    print("what is your name ")
    name=input()
    print("nice to meet you ",name)
    showhelp()
    while True:
        user_input=input("Enter your choice : ")
        if "recommend" in user_input or "suggest" in user_input:
            recommend()
        elif "exit" in user_input or "bye" in user_input:
            print(Fore.CYAN + "TravelBot: Safe travels! Goodbye!")
            break
        else:
            print(Fore.RED + "TravelBot: Could you rephrase?")
            

         

if __name__=="__main__":
    startchat()