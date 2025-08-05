#TODO: Create a letter using starting_letter.txt
with open("Input/Letters/starting_letter.txt") as f:
    starting_letter = f.read()
with open("Input/Names/invited_names.txt") as name:
    names_list = name.readlines()
    # for each name in invited_names.txt
    for n in names_list:
        n = n.strip()
        # Replace the [name] placeholder with the actual name.
        new_letter = starting_letter.replace("[name]",n)

        #Save the letters in the folder "ReadyToSend".
        with open(f"Output/ReadyToSend/letter_for_{n}",'w') as output:
            output.write(new_letter)
    
#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp