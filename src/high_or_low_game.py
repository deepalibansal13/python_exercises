
questions = [
    {'name': 'Ronaldo', 'follower_count': '250123', 'description': 'football player','location': 'portugal' },
    {'name': 'Ariana Grande', 'follower_count': '183', 'description': 'musician and actress','location': 'united states of america' },
    {'name': 'Kim kardasian', 'follower_count': '183456', 'description': 'Entertainment TV star','location': 'united states of america' },
    {'name': 'virat kohli', 'follower_count': '193456', 'description': 'cricketer','location': 'India' },
    {'name': 'Dwane johnson', 'follower_count': '160345', 'description': 'Actor and Wrestler','location': 'united states of america' },
    {'name': 'Dua Lipa', 'follower_count': '150345', 'description': 'Actor and singer','location': 'united states of america' }
            ]

def calculate_score(option1, option2 , count1, count2 , score):
    print(f"A : {option1}")
    print("OR")
    print(f"B : {option2}")
    inp = input("Who has more followers? A or B")
    if inp.upper() == "A" and (int(count1) > int(count2)):
         print("you are right")
         score += 1
         print(f"your score is :{score}")
    elif inp.upper() == "B" and (int(count2) > int(count1)):
         print("you are right")
         score += 1
         print(f"your score is :{score}")
    else:
        print("you are wrong.")
        score = 0
    return score
 

# score tracking

#new option B should be new not the one already part of the game
#A or B -> correct answer becomes A and new option becomes B

print(" Who do you think has more instagram follower count? ")
score = 0
current = ""
previous = ""
final_score = 0

for x in questions:
    current = f"{x['name']} who is {x['description']}  : from {x['location']}"
    #print(f"current : {current}")
    current_count = f"{x['follower_count']}"
    #print(current_count)
    if previous == "":
        previous = current
        previous_count = current_count
    else:
        #print(f"previous {previous}")
        score = calculate_score(current , previous, current_count, previous_count,score)
        if score != 0:
            final_score = score
        if score == 0:
            print(f" You are wrong!! your final score is : {final_score}")
            break
        previous = current
        previous_count = current_count
    

