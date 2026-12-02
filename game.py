from logs import show_game_opning,show_players_hand,show_discard,show_game_menu
from logs import show_comp_choice
from cards import gen_deck,shufle_deck,deal_cards,get_name,create_hands,draw_card
from game_details import draw_flow,take_top_discard_flow_player,calc_comp_choise,end_game_flow
from game_details import take_top_discard_flow_comp,draw_flow_comp
def run_game():
    show_game_opning()
    deck = gen_deck()
    shufle_deck(deck)
    name = get_name()
    indexes_player = [0,3]
    indexes_computer = [0,3]
    player,computer = create_hands(name)
    deal_cards(deck,[player["hand"],computer["hand"]])
    discard = draw_card(deck)
    show_discard(discard)
    count = 0
    while True:
        if len(deck) == 0:
            end_game_flow(player,computer)
            break
        if count % 2 == 0:
            show_players_hand(player["hand"],indexes_player)
            choice = show_game_menu()
            if choice == "1":
                discard = draw_flow(player,deck,indexes_player)
            elif choice == "2":
                discard = take_top_discard_flow_player(player,discard,indexes_player)
            elif choice == "3":
                end_game_flow(player,comp)
        else:
            print("computer hand:", computer["hand"])
            choice = calc_comp_choise(computer,discard,indexes_computer)
            show_comp_choice(choice)
            if choice == "draw":
                discard = draw_flow_comp(computer,deck,indexes_computer)                
            else:
                discard = take_top_discard_flow_comp(computer,discard,indexes_computer)
            print("computer hand:", computer["hand"])
        if choice == "3":
            end_game_flow(player,computer)
            break

        count += 1
        
        
        
run_game()