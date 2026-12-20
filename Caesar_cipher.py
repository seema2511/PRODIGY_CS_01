# { Requirements: Create a Python program that can encrypt and decrypt text using
#  the Caesar Cipher algorithm. 
# Allow users to input a message and a shift value to perform encryption and decryption. }

# A B C D E F G H I J K L M N O P Q R S T U V W X Y Z 
# D E F G H I J K L M N O P Q R S T U V W X Y Z A B C 

message = input("Enter the message: ")
message = message.upper()

shift = int(input("Enter the shift key: "))

choice = input("Enter your choice (encrypt/decrypt): ")
result = ""
if choice.lower() == "decrypt":
    shift = -shift
for letter in message:
    if letter.isalpha():
        position = ord(letter) - ord('A')
        new_position = (position + shift) % 26
        new_letter = chr(new_position + ord('A'))
        result += new_letter
    else:
        result += letter
print("Result:", result)

