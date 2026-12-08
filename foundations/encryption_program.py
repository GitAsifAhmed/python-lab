import random
import string

# Build character set and shuffled key
chars = " " + string.punctuation + string.digits + string.ascii_letters
key_list = list(chars)
random.shuffle(key_list)
key = "".join(key_list)

# Create fast translation tables for encryption and decryption
encrypt_table = str.maketrans(chars, key)
decrypt_table = str.maketrans(key, chars)


def encrypt(message: str) -> str:
    return message.translate(encrypt_table)


def decrypt(cipher_text: str) -> str:
    return cipher_text.translate(decrypt_table)


while True:
    choice = input("\nChoose an option — (E)ncrypt, (D)ecrypt, or (Q)uit: ").strip().lower()

    if choice == 'e':
        plain_text = input("Enter a message to encrypt: ")
        encrypted = encrypt(plain_text)
        print(f"Original message : {plain_text}")
        print(f"Encrypted message: {encrypted}")

    elif choice == 'd':
        cipher_text = input("Enter the message to decrypt: ")
        decrypted = decrypt(cipher_text)
        print(f"Encrypted message: {cipher_text}")
        print(f"Decrypted message: {decrypted}")

    elif choice == 'q':
        print("Exiting cipher program. Goodbye!")
        break

    else:
        print("Invalid choice! Please select E, D, or Q.")