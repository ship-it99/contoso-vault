def count_letters(message: str) -> int:
    count: int = 0
    for character in message:
        if ("A" <= character <= "Z") or ("a" <= character <= "z"):
            count = count + 1
    return count


message: str = input("Message: ")
letter_count: int = count_letters(message)
print(f"Letters: {letter_count}")