def caesar_cipher(text, shift, mode):
    result = ""
    
    # Reverse the shift if decrypting
    if mode == "decrypt":
        shift = -shift
        
    for char in text:
        if char.isalpha():
            # Determine ASCII offset (65 for uppercase, 97 for lowercase)
            start = ord('A') if char.isupper() else ord('a')
            # Shift character and wrap around the 26-letter alphabet
            shifted_char = chr((ord(char) - start + shift) % 26 + start)
            result += shifted_char
        else:
            # Keep spaces, numbers, and symbols unchanged
            result += char
            
    return result

def main():
    print("--- Caesar Cipher Tool ---")
    mode = input("Type 'encrypt' to encode or 'decrypt' to decode: ").strip().lower()
    
    if mode not in ["encrypt", "decrypt"]:
        print("Invalid mode. Please restart and choose 'encrypt' or 'decrypt'.")
        return

    message = input("Enter your message: ")
    
    try:
        shift = int(input("Enter the shift value (integer): "))
    except ValueError:
        print("Invalid shift value. Please enter a whole number.")
        return

    output = caesar_cipher(message, shift, mode)
    print(f"\nResult ({mode}ed): {output}")

if __name__ == "__main__":
    main()
