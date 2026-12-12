ALPHABET_SIZE: int = 26
 
 #1 Shifting a single character
def shift_char(character: str, key: int) -> str:
    first_letter: str
    last_letter: str
 
    if "A" <= character <= "Z":
        first_letter = "A"
        last_letter = "Z"
    elif "a" <= character <= "z":
        first_letter = "a"
        last_letter = "z"
    else:
        return character
 
    shifted: int = ord(character) + key
 
    if shifted > ord(last_letter):
        shifted -= ALPHABET_SIZE
 
    if shifted < ord(first_letter):
        shifted += ALPHABET_SIZE

    return chr(shifted)
 
 #2 Encrypting a whole message
def encrypt(message: str, key: int) -> str:
    ciphertext: str = ""
    character: str
 
    for character in message:
        ciphertext += shift_char(character, key)

    return ciphertext
 
 
#3 Decrypting a whole message
def decrypt(ciphertext: str, key: int) -> str:

    return encrypt(ciphertext, -key)

#4 Main program
message: str = input("Message: ")
key: int = int(input("Key: "))
 
ciphertext: str = encrypt(message, key)
print("Ciphertext:", ciphertext)
 
plaintext: str = decrypt(ciphertext, key)
print("Plaintext:", plaintext)
 
assert plaintext == message