from cards import replace_card,draw_card
from logs import show_draw,show_draw_menu,get_replace_index,show_discard,show_players_hand,show_wining
from helpers import add_index,gen_value_cards,check_indexes_nown
import random

def draw_flow(player,deck,indexes:list):
    card = draw_card(deck)
    show_draw(card,player["name"])
    choice = show_draw_menu()
    if choice == "1":
        show_discard(card,player["name"])
    elif choice == "2":
        index = int(get_replace_index())
        card = replace_card(player["hand"],card,index)
        show_discard(card,player["name"])
        add_index(indexes,index)
    return card

def take_top_discard_flow_player(player,discard,indexes):
    index = int(get_replace_index())
    discard = replace_card(player["hand"],discard,index)
    add_index(indexes,index)
    show_discard(discard,player["name"])
    return discard

def calc_comp_choise(computer,discard,indexes):
    values = gen_value_cards(computer["hand"])
    value_card = gen_value_cards([discard])
    if check_indexes_nown(indexes,computer["hand"]) and sum(values) < 5:
        return "3"
    draw = False
    take = False
    if value_card > 1:
        return "draw"
    for i in range(len(values)):
        if i not in indexes:
            return "take"
        if values[i] >= value_card:
            draw = True
    if draw:
        return "draw"
    else:
        return "take"

def calc_comp_index(hand,card,indexes):
    values = gen_value_cards(hand)
    value_card = gen_value_cards([card])
    if value_card < max(values):
        return values.index(max(values))
    not_nown_indexes = [index for index in range(len(values)) if index not in indexes]
    if not_nown_indexes:
        return random.choice(not_nown_indexes)   
    return None

def take_top_discard_flow_comp(computer,discard,indexes):
    index = calc_comp_index(computer["hand"],discard,indexes)
    discard = replace_card(computer["hand"],discard,index)
    add_index(indexes,index)
    show_discard(discard,computer["name"])
    return discard


def draw_flow_comp(computer,deck,indexes):
    card = draw_card(deck)
    index = calc_comp_index(computer["hand"],card,indexes)
    if index:
        card = replace_card(computer["hand"],card,index)
        add_index(indexes,index)
    show_discard(card,computer["name"])
    return card


def calc_game_result(player_hand,comp_hand):
    player_values = gen_value_cards(player_hand)
    comp_values = gen_value_cards(comp_hand)
    return sum(player_values),sum(comp_values)

def calc_winner(player_name,player_result,comp_result):
    if player_result < comp_result:
        return player_name
    elif player_result > comp_result:
        return "computer"
    else:
        return "draw"

def end_game_flow(player,comp):
    player_result,comp_result = calc_game_result(player["hand"],comp["hand"])
    winner = calc_winner(player["name"],player_result,comp_result)
    show_wining(player,comp,player_result,comp_result,winner)
