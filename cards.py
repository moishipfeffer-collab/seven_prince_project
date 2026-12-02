from helpers import check_empty
import random 

def gen_deck():
    deck = []
    types = ["♠︎","♥︎","♦︎","♣︎"]
    values = ["A","2","3","4","5","6","7","8","9","10","J","Q","K"]
    for value in values:
        for t in types:
            deck.append(f"{value}{t}")
    return deck

def shufle_deck(deck):
    count = 0
    while count < 1000:
        index_1 = random.randint(0,51)
        index_2 = random.randint(0,51)
        if index_1 != index_2:
            keeper = deck[index_1]
            deck[index_1] = deck[index_2]
            deck[index_2] = keeper
            count += 1 

def get_name():
    while True:
        name = input("Name?> ")
        if check_empty(name):
            return name
        print("Name can not be empty")

def add_cards_to_hand(hand:list,cards:list,num):
    for i in range(num):
        hand.append(cards.pop(0))


def deal_cards(deck:list,hands:list[list]):
    for i in range(4):
        for hand in hands:
            add_cards_to_hand(hand,deck,1)

def draw_card(deck:list):
    card = deck.pop(0)
    return card

def replace_card(hand,card,index):
    for i in range(len(hand)):
        if i == index:
            keep_card = hand[i] 
            hand[i] = card
            return keep_card

def create_hands(name):
    player = {"name":name,"hand":[]}
    computer = {"name":"computer","hand":[]}
    return player,computer



    








def get_cards_by_index(chosen_indexes:list,hand:list):
    chosen_cards = []
    for i in range(len(hand)):
        if str(i+1) in chosen_indexes:
            chosen_cards.append(hand[i])
    return chosen_cards

def change_cards_index(chosen_cards:list,hand:list,deck):
    for i in range(len(hand)):
        if hand[i] in chosen_cards:
            hand[i] = deck.pop(0)

def change_cards(chosen_indexes:list,hand:list,deck):
    chosen_cards = get_cards_by_index(chosen_indexes,hand)
    change_cards_index(chosen_cards,hand,deck)
    return_cards(chosen_cards,deck)

def take_cards_back(hands:list[list]):
    cards = []
    for hand in hands:
        for card in hand:
            cards.append(card)
    return cards

def return_cards(cards:list,deck:list):
    for card in cards:
        deck.append(card)


def get_lowest_indexes(lown_values,value_deck):
    indexes = []
    sorted_list = get_sorted_values(lown_values)
    three_values = sorted_list[:3]
    for i in range(len(three_values)):
        indexes.append(str(value_deck.index(three_values[i])+1))
    return indexes       


def get_comp_chosen_indexes(comp_hand:list):
    value_deck = gen_value_cards(comp_hand)
    lown_values = get_lown_values(value_deck)
    indexes = get_lowest_indexes(lown_values,value_deck)
    return indexes