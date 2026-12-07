import random

print (" Lets play Rock, Paper , Scissor game!! ")
user_input = int(input(" Select 0 for Rock, 1 for Paper and 2 for Scissors "))
computer_input = random.randint(0,2)

if user_input == computer_input:
    print (" Try Again ")
elif user_input == 0:
     print (" you choose Rock")
     if computer_input == 2:
          print (" Computer choose Scissor, You Win!! ")
     else:
          print (" Computer choose Paper, You Loose!! ")
elif user_input == 1:
     print (" you choose Paper")
     if computer_input == 2:
          print (" Computer choose Scissor, You Loose!! ")
     else:
          print (" Computer choose Paper, You Win!! ")
elif user_input == 2:
     print (" you choose Scissor")
     if computer_input == 1:
          print (" Computer choose Rock, You Win!! ")
     else:
          print (" Computer choose Paper, You Loose!! ")