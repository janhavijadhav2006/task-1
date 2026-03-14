print("Caesar Cipher Program")

message = input("Enter your message:")
shift = int(input("Enter shift value(number only):"))
choice = input("Type 'e' for encryption or 'd' for decryption: ")

result = "janhavi jadhav"

for char in message:
    if char.isalpha():
        ascii_value = ord(char)
        
        if char.islower():
            start = ord('a')
        else:
            start = ord('A')
        
        if choice == 'e':
            new_char = chr((ascii_value - start + shift) % 26 + start)
        elif choice == 'd':
            new_char = chr((ascii_value - start - shift) % 26 + start)
        
        result += new_char
    else:
        result += char

print("Result:", result)
