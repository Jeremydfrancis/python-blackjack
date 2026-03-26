"""
Jeremy Francis
2026_03_24
BLACKJACK
"""

import random
from art import logo
from data import cards, suits


def create_deck():
    deck = []
    for suit in suits:
        for card, value in cards.items():
            deck.append({"suit": suit, "card": card, "value": value})
    random.shuffle(deck)
    return deck


def get_play_input():
    while True:
        play = input("\nWould you like to play a game of blackjack? (y/n) ").lower()
        if play == "y" or play == "n":
            return play
        else:
            print(f"\n'{play}' is invalid, please try again.")


def get_bet_input():
    while True:
        try:
            bet = int(input("\nMinimum bet is $5. Enter your bet: $"))
            if bet >= 5:
                return bet
            else:
                print(
                    f"\n'{bet}' Is Too Low: Please enter a bet greater than or equal to 5"
                )
        except ValueError:
            print("\nINVALID INPUT: Please enter a number greater than or equal to 5")


def deal_first_cards(deck):
    player_hand = []
    dealer_hand = []
    for _ in range(2):
        player_hand.append(deck.pop())
        dealer_hand.append(deck.pop())
    return player_hand, dealer_hand


def calculate_score(hand):
    total = 0
    aces = 0
    for card in hand:
        total += card["value"]
        if card["card"] == "Ace":
            aces += 1
    while total > 21 and aces > 0:
        total -= 10
        aces -= 1
    return total


def check_blackjack(hand):
    return calculate_score(hand) == 21


def player_hit_stand():
    while True:
        choice = input("Hit or stand? (h/s): ").lower()
        if choice == "h":
            return True
        elif choice == "s":
            return False
        else:
            print(f"'{choice}' Is Invalid. Please enter 'h' or 's'.")


def deal_card_player(deck, player_hand):
    player_hand.append(deck.pop())
    return player_hand


def check_bust(hand):
    return calculate_score(hand) > 21


def deal_card_dealer(deck, dealer_hand):
    dealer_hand.append(deck.pop())
    return dealer_hand


def determine_winner(player_hand, dealer_hand):
    player_score = calculate_score(player_hand)
    dealer_score = calculate_score(dealer_hand)
    if player_score > 21:
        return "Player Busts - DEALER WINS"
    elif dealer_score > 21:
        return "Dealer Busts - PLAYER WINS"
    elif player_score > dealer_score:
        return "PLAYER WINS"
    elif dealer_score > player_score:
        return "DEALER WINS"
    else:
        return "IT'S A TIE"


def display_hand(hand, hide_dealer_card=False):
    if hide_dealer_card:
        print(f"  {hand[0]['card']} of {hand[0]['suit']}")
        print("  [Hidden Card]")
    else:
        for card in hand:
            print(f"  {card['card']} of {card['suit']}")


def dealer_turn(deck, dealer_hand):
    while calculate_score(dealer_hand) < 17:
        dealer_hand.append(deck.pop())
    return dealer_hand


def update_balance(balance, bet, result):
    if "PLAYER WINS" in result:
        balance += bet
    elif "DEALER WINS" in result:
        balance -= bet
    return balance


def can_afford_bet(balance, bet):
    return bet <= balance


def main():
    print(logo)
    balance = 100
    while True:
        print(f"\nYour current balance is: ${balance}")
        user_input = get_play_input()
        if user_input == "n":
            print("\nThanks for playing!")
            break
        if balance < 5:
            print("\nYou don't have enough money to play. Game over.")
            break

        while True:
            bet = get_bet_input()
            if can_afford_bet(balance, bet):
                break
            else:
                print(f"\nYou can't afford that bet. Your balance is ${balance}.")
        deck = create_deck()
        player_hand, dealer_hand = deal_first_cards(deck)
        print("\n--- INITIAL DEAL ---")
        print("Your hand:")
        display_hand(player_hand)
        print(f"Your score: {calculate_score(player_hand)}")
        print("\nDealer's hand:")
        display_hand(dealer_hand, hide_dealer_card=True)
        if check_blackjack(player_hand):
            print("\nBLACKJACK! You win!")
            balance = update_balance(balance, bet, "PLAYER WINS")
        else:
            while True:
                hit = player_hit_stand()

                if hit:
                    deal_card_player(deck, player_hand)
                    print("\nYour hand:")
                    display_hand(player_hand)
                    print(f"Your score: {calculate_score(player_hand)}")
                    if check_bust(player_hand):
                        print("\nYou busted!")
                        break
                else:
                    print("\nYou chose to stand.")
                    break
            print("\n--- DEALER'S TURN ---")
            print("Dealer reveals hidden card:")
            display_hand(dealer_hand)
            dealer_turn(deck, dealer_hand)
            print("Dealer's final hand:")
            display_hand(dealer_hand)
            print(f"Dealer's score: {calculate_score(dealer_hand)}")
            result = determine_winner(player_hand, dealer_hand)
            print(f"\n*** {result} ***")
            balance = update_balance(balance, bet, result)

        print(f"Balance after round: ${balance}")


if __name__ == "__main__":
    main()
