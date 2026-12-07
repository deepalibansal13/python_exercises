import random

list_of_words = ["MOUSE", "RAT" , "CAT" , "DOG" , "LION" , "TIGER"]

selected_word = random.choice(list_of_words)

#print(selected_word)

user_word_temp = []
for x in selected_word:
    user_word_temp.append("_")

user_word=""
for x in user_word_temp:
    user_word += "_ "

print(f"Guess the word ? {user_word}")



number_of_lives = 6

while number_of_lives > 0 and user_word_temp.__contains__("_"):
    input_letter = input(" Guess a Letter ")
    letter_pos = 0
    letter_found=False
    for x in selected_word:
        if x == input_letter.upper():
            print(f"your letter {x} is present in word")
            user_word_temp[letter_pos]=x
            letter_found=True
        letter_pos += 1
    print(user_word_temp)
    if not letter_found:
         number_of_lives-= 1
         print (f" you have {number_of_lives} left")

if not user_word_temp.__contains__("_"):
    final_user_word=""
    for x in user_word_temp:
            final_user_word += x
    print(f" you guessed the word {final_user_word}")
else:
     print(" you have lost all lives")