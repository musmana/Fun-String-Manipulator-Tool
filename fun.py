# Project Description: 
# Create a Python program that takes a sentence from the user and performs 
# various string manipulations, displaying the results in a structured format.

# Taking user input 
sentence = input("Enter a sentence: ").strip()

# Performing string manipulations 
uppercase = sentence.upper() 
lowercase = sentence.lower() 
first_char = sentence[0] if sentence else "Empty string"
last_char = sentence[-1] if sentence else "Empty string"
reversed_sentence = sentence[::-1] 
repeated_sentence = sentence * 3 

# Formatting a new string 
if sentence:
    first_word = sentence.split()[0] 
    formatted_output = f"Learning {first_word} is really FUN!"
else:
    formatted_output = "Please enter a valid sentence!"

# Displaying results 
result = f""" 
Fun String Manipulator  
---------------------------- 
Original Sentence  : {sentence} 
Uppercase         : {uppercase} 
Lowercase         : {lowercase} 
First Character   : {first_char} 
Last Character    : {last_char} 
Reversed Sentence : {reversed_sentence} 
Repeated Sentence : {repeated_sentence} 
Formatted Output  : {formatted_output} 
---------------------------- 
""" 
print(result)