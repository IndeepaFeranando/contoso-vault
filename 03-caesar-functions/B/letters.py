# Step 1: count_letters (counts the letters in a message)
def count_letters(message: str) -> int:
    count: int = 0
    character: str

    for character in message:
        if character.isalpha():
            count += 1

    return count


# Step 2: main program

message: str = input("Message: ")

print("Letters:", count_letters(message))