def shift_char(character: str, key: int) -> str:
    code: int = ord(character)

    if "A" <= character <= "Z":
        shifted: int = code + key
        if shifted > ord("Z"):
            shifted = shifted - 26
        if shifted < ord("A"):
            shifted = shifted + 26
        return chr(shifted)

    if "a" <= character <= "z":
        shifted: int = code + key
        if shifted > ord("z"):
            shifted = shifted - 26
        if shifted < ord("a"):
            shifted = shifted + 26
        return chr(shifted)

    return character


def encrypt(message: str, key: int) -> str:
    result: str = ""
    for character in message:
        result = result + shift_char(character, key)
    return result


def decrypt(ciphertext: str, key: int) -> str:
    return encrypt(ciphertext, -key)


message: str = input("Message: ")
key: int = int(input("Key: "))

ciphertext: str = encrypt(message, key)
print(f"Ciphertext: {ciphertext}")

plaintext: str = decrypt(ciphertext, key)
print(f"Plaintext: {plaintext}")

assert plaintext == message