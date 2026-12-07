def cypher (input_message,shift,operation_name):
    print(f"String for encoding is {input_message} with shift number as : {shift}")

    letters_list = ["a","b","c","d","e","f","g","h","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
    output_string = ""
    if operation_name.upper() == "ENCODE":
        for x in input_message:
            if x not in letters_list:
                 output_string += x
            else:
                 print(letters_list.index(x.lower()))                 
                 shift_new = (letters_list.index(x.lower())+ int(shift)) % len(letters_list)
                 output_string += letters_list[shift_new]


    if operation_name.upper() == "DECODE":
        for x in input_message:
            if x not in letters_list:
                 output_string += x
            else:
                 shift_new = (letters_list.index(x.lower())- int(shift)) % len(letters_list)
                 output_string += letters_list[shift_new]
    
    print(f" output string is : {output_string} ")


operation_name = input ("Do you want to encode or decode?")
input_message = input ("type your message ")
shift = input (" Type your shift number ")

cypher(input_message=input_message,operation_name=operation_name,shift=shift)
