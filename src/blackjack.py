import random

def calc_score(cards):
    return sum(cards)

def check_winner(dealer_cards, user_cards):
    user_score = calc_score(user_cards)
    dealer_score = calc_score(dealer_cards)
    if dealer_score > 21 or (user_score > dealer_score and dealer_score <21 and user_score <= 21):
        return "You Win!!"
    if user_score > 21 or (dealer_score > user_score and user_score <21 and dealer_score <= 21):
        return "Delaer Wins!!"
    if user_score <=21 and dealer_score <= 21 and user_score == dealer_score:
        return "No One Wins!!"

deck_cards = [11,2,3,4,5,6,7,8,9,10,10,10,10]
user_cards = []
dealer_cards = []

print(" Welcome to Blackjack :")

user_cards.append(random.choice(deck_cards))
dealer_cards.append(random.choice(deck_cards))

identifier = 0 
while identifier == 0:
    if calc_score(dealer_cards) < 16:
        dealer_cards.append(random.choice(deck_cards))

    print(f" Your cards : {user_cards} , Current total {calc_score(user_cards)}")

    if calc_score(user_cards) > 0:
        if calc_score(user_cards) > 21:
            identifier=1
        else:
            another_card=input(" Try 'y' to get another card or 'n' to pass")
            if another_card.upper() == 'Y':
                user_cards.append(random.choice(deck_cards))
            if another_card.upper() == 'N':
                identifier=1

print(f" Dealer cards: {dealer_cards} , Current total {calc_score(dealer_cards)}")

if calc_score(user_cards) < 16:
    user_cards.append(random.choice(deck_cards))

print(check_winner(dealer_cards,user_cards))
