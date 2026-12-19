
ALPHABET_SIZE: int = 26


#1 Shifting a single character
def shift_char(character: str, key: int) -> str:
    
    if not character.isalpha():
        return character

    first_letter: str = "a"
    if character.isupper():
        first_letter = "A"

    position: int = ord(character) - ord(first_letter)
    shifted: int = (position + key) % ALPHABET_SIZE

    return chr(ord(first_letter) + shifted)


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