def caesar_encrypt(plaintext, shift):
    """
    PROCESS LOGIC: ENCRYPTION
    Formula: E_n(x) = (x + n) % 26
    """
    ciphertext = ""
    for char in plaintext:
        # Handle uppercase letters (ASCII 65 to 90)
        if char.isupper():
            # Subtract base (65), add key, modulo 26, add base back
            encrypted_char = chr((ord(char) - 65 + shift) % 26 + 65)
            ciphertext += encrypted_char
        # Handle lowercase letters (ASCII 97 to 122)
        elif char.islower():
            encrypted_char = chr((ord(char) - 97 + shift) % 26 + 97)
            ciphertext += encrypted_char
        else:
            # EDGE CASE: Keep spaces, punctuation, and numbers as they are
            ciphertext += char
            
    return ciphertext


def caesar_decrypt(ciphertext, shift):
    """
    PROCESS LOGIC: REVERSE ENGINEERING (DECRYPTION)
    Formula: D_n(x) = (x - n) % 26
    """
    plaintext = ""
    for char in ciphertext:
        # Handle uppercase letters
        if char.isupper():
            # Subtract base (65), subtract key, modulo 26, add base back
            decrypted_char = chr((ord(char) - 65 - shift) % 26 + 65)
            plaintext += decrypted_char
        # Handle lowercase letters
        elif char.islower():
            decrypted_char = chr((ord(char) - 97 - shift) % 26 + 97)
            plaintext += decrypted_char
        else:
            # EDGE CASE: Maintain spaces and punctuation
            plaintext += char
            
    return plaintext


def main():
    print("==================================================")
    print("   DecodeLabs Cryptographic Engine - Project 2   ")
    print("==================================================\n")
    
    # 1. INPUT CYCLE
    user_text = input("Enter the plaintext message to secure: ")
    
    # Validation loop for a clean, professional development practice
    while True:
        try:
            shift_key = int(input("Enter your numeric shift key (e.g., 3): "))
            break
        except ValueError:
            print("Invalid input. Please enter a valid integer for the shift.")

    print("\n--- PROCESSING DATA IN TRANSIT ---")
    
    # 2. PROCESS & OUTPUT CYCLE
    # Run Encryption
    encrypted_message = caesar_encrypt(user_text, shift_key)
    
    # Run Decryption to validate the logic
    decrypted_message = caesar_decrypt(encrypted_message, shift_key)
    
    # Displaying deliverables
    print(f"\n[+] Original Plaintext : {user_text}")
    print(f"[+] Encrypted Ciphertext: {encrypted_message}")
    print(f"[+] Decrypted Verification: {decrypted_message}")
    
    # Verify exact match
    if user_text == decrypted_message:
        print("\n[SUCCESS] Integrity verified! Data reversibility achieved perfectly.")
    else:
        print("\n[ERROR] Logic discrepancy detected in validation phase.")

if __name__ == "__main__":
    main()