# Function to count letters
def count_letters(message: str) -> int:
    count: int = 0
    character: str

# Count only Letters (A-Z, a-z)
    for character in message:
        if "A" <= character <= "Z" or "a" <= character <= "z":
            count += 1
    return count


# Main program
message: str = input("Message: ")

print("Letters:", count_letters(message))