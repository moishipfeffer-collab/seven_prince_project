def check_empty(input:str):
    if not input:
        return False
    else:
        return True

def gen_value_cards(cards:list):
    value_deck = []
    value_dict = {"J":0,"Q":12,"K":13,"A":1,"7":0}
    for card in cards:
        if card[0] in ["J","Q","K","A","7"]:
            value_deck.append(value_dict[card[0]])
        elif card[1] == "0":
            value_deck.append(10)
        else:
            value_deck.append(int(card[0]))
    if len(value_deck) == 1:
        return value_deck[0]
    return value_deck

def validate_menu_choice(choice,choices:list):
    if choice in choices:
        return True
    print("Invalid choise, try again")
    return False

def add_index(indexes:list,index):
    if index not in indexes:
        indexes.append(index)

def check_indexes_nown(indexes,hand):
    for i in range(len(hand)):
        if i not in indexes:
            return False
    return True