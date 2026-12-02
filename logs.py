from helpers import validate_menu_choice
def show_game_opning():
    print("\n========== SEVEN PRINCE GAME ===========")

def show_players_hand(hand,indexes:list):
    print("================================")
    print("Your cards")
    for i in range(len(hand)):
        if i % (len(hand) - 1) != 0 or i == 0:
            if i in indexes:
                print(f"[{i}] {hand[i]}",end=" | ")
            else:
                print(f"[{i}] ?",end=" | ")
        else:
            print(f"[{i}] {hand[i]}")
    
def show_discard(card,player:str | None = None):
    if not player:
        print(f"\nTop discard: {card}")
    else:
        print(f"\n{player} discarded: {card}")

def show_draw(card,player):
    print(f"\n{player} draw: {card}")

def show_game_menu():
    while True:
        choice = input("""1. Draw from deck
2. Take top discard
3. End game
Choice? > """)
        if validate_menu_choice(choice,["1","2","3"]):
            return choice

def show_draw_menu():
    while True:
        choice = input("""
1. Discard this card
2. Replace one of your cards
Choice? > """) 
        if validate_menu_choice(choice,["1","2"]):
            return choice 


def get_replace_index():
    while True:
        index = input("Which card do you want to replace (0-3)? > ")
        if validate_menu_choice(index,["0","1","2","3"]):
            return index

def show_comp_choice(choice):
    print("================================")
    if choice == "draw":
        print("Computer drew from the deck.")
    else:
        print("Computer takes the discard")

def show_wining(player,computer,player_result,comp_result,winner):
    print("\n===========================================")
    print("Final results\n")
    print(f"{player['name']}:",end="  ")
    print(" | ".join(player["hand"]),end=" = ")
    print(f"{player_result} points")
    print(f"{computer['name']}:",end="  ")
    print(" | ".join(computer["hand"]),end=" = ")
    print(f"{comp_result} points\n")
    if winner != "draw":
        print(f"\n{winner} wins!")
    else:
        print("\ndraw!")
    print("=============================================")