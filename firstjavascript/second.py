"""
Secret Code Generator - Caesar Cipher based
Author: [Your Name]
Date: [Today's Date]

Description:
A simple command-line tool to encode or decode messages using Caesar cipher logic.
"""

def encode_message(message: str, shift: int) -> str:
    """
    Encodes a message using Caesar cipher by shifting letters forward.
    
    Parameters:
        message (str): The original message to encode.
        shift (int): The number of positions to shift each letter.
    
    Returns:
        str: The encoded message.
    """
    result = []

    for char in message:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shifted_char = chr((ord(char) - base + shift) % 26 + base)
            result.append(shifted_char)
        else:
            result.append(char)  # Leave non-letters unchanged

    return ''.join(result)


def decode_message(message: str, shift: int) -> str:
    """
    Decodes a Caesar cipher message by reversing the shift.

    Parameters:
        message (str): The encoded message to decode.
        shift (int): The original shift used during encoding.
    
    Returns:
        str: The decoded message.
    """
    return encode_message(message, -shift)


def get_user_choice() -> str:
    """
    Displays a menu and gets the user's choice.
    
    Returns:
        str: The selected menu option ('1', '2', or '3').
    """
    print("\n--- Secret Code Generator ---")
    print("1. Encode a message")
    print("2. Decode a message")
    print("3. Exit")

    while True:
        choice = input("Please select an option (1-3): ").strip()
        if choice in ('1', '2', '3'):
            return choice
        print("Invalid selection. Please enter 1, 2, or 3.")


def get_shift_value() -> int:
    """
    Prompts the user to enter a valid integer shift value.
    
    Returns:
        int: The shift number.
    """
    while True:
        try:
            shift = int(input("Enter shift number (e.g., 3): "))
            return shift
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


def main():
    """
    Main function to run the Secret Code Generator.
    """
    print("Welcome to the Secret Code Generator!")

    while True:
        choice = get_user_choice()

        if choice == '1':
            # Encoding
            text = input("Enter the message to encode: ")
            shift = get_shift_value()
            encoded = encode_message(text, shift)
            print(f"Encoded Message: {encoded}")

        elif choice == '2':
            # Decoding
            text = input("Enter the message to decode: ")
            shift = get_shift_value()
            decoded = decode_message(text, shift)
            print(f"Decoded Message: {decoded}")

        elif choice == '3':
            # Exit
            print("Thank you for using the Secret Code Generator. Goodbye!")
            break


# Entry point
if __name__ == "__main__":
    main()