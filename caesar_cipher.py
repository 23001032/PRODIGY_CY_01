# PRODIGY_CY_01 - Caesar Cipher Encryption & Decryption Tool
# Author: Nemadandila Vhugala - Cybersecurity Enthusiast

def caesar_encrypt(text, shift): 
    
    result = ""
    for char in text:
        if char.isupper():
            result += chr((ord(char) + shift - 65) % 26 + 65)
        elif char.islower():
            result += chr((ord(char) + shift - 97) % 26 + 97)
        else:
            result += char
    return result
def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)

def main():
    print("Welcome to the Caesar Cipher Tool!")
    while True:
        choice = input("Would you like to (E)ncrypt or (D)ecrypt? ").upper()
        if choice in ['E', 'D']:
            break
        else:
            print("Invalid choice! Please select either 'E' or 'D'.")
    text = input("Enter the text: ")

    while True:
        try:
            shift = int(input("Enter shift value (1-25): "))
            if 1 <= shift <= 25:
                break
            else:
                print("Please enter a number between 1 and 25!")
        except ValueError:
            print("Please enter a valid number!")

    if choice == 'E':
        encrypted_text = caesar_encrypt(text, shift)
        print(f"\nEncrypted Text: {encrypted_text}")
    elif choice == 'D':
        decrypted_text = caesar_decrypt(text, shift)
        print(f"\nDecrypted Text: {decrypted_text}")
    else:
        print("Invalid choice! Please select either 'E' or 'D'.")

if __name__ == '__main__':
    main()
