def read_file(file_path):
    print(f"Reading from file: {file_path}")
    try:
        with open(file_path, "r") as file:
            return file.read()
    except Exception as e:
        print(f"Error reading file {file_path}: {e}")
        return ""

def write_file(file_path, content):
    print(f"Writing to file: {file_path}")
    try:
        with open(file_path, "w") as file:
            file.write(content)
        print(f"File written successfully to {file_path}")
    except Exception as e:
        print(f"Error writing to file {file_path}: {e}")

def shift_char(c, shift, is_decryption=False):
    if c.islower():
        base = ord('a')
        num_letters = 26
    elif c.isupper():
        base = ord('A')
        num_letters = 26
    else:
        return c  # Non-alphabetic characters remain the same
    
    shift = shift if not is_decryption else -shift
    return chr((ord(c) - base + shift) % num_letters + base)

def encrypt_text(text, shift1, shift2):
    print(f"Encrypting text with shift1={shift1} and shift2={shift2}")
    encrypted_text = []

    for char in text:
        if char.islower():
            encrypted_text.append(shift_char(char, shift1))
        elif char.isupper():
            encrypted_text.append(shift_char(char, shift2))
        else:
            encrypted_text.append(char)

    encrypted_text_str = ''.join(encrypted_text)
    print(f"Encrypted text: {encrypted_text_str[:100]}...")  # Show first 100 characters for debugging
    return encrypted_text_str

def decrypt_text(text, shift1, shift2):
    print(f"Decrypting text with shift1={shift1} and shift2={shift2}")
    decrypted_text = []

    for char in text:
        if char.islower():
            decrypted_text.append(shift_char(char, shift1, is_decryption=True))
        elif char.isupper():
            decrypted_text.append(shift_char(char, shift2, is_decryption=True))
        else:
            decrypted_text.append(char)

    decrypted_text_str = ''.join(decrypted_text)
    print(f"Decrypted text: {decrypted_text_str[:100]}...")  # Show first 100 characters for debugging
    return decrypted_text_str

def main():
    print("Script is running...")

    # Set shifts
    shift1 = int(input("Enter the value for shift1: "))
    shift2 = int(input("Enter the value for shift2: "))

    # Read the original text from file
    original_text = read_file("raw_text.txt")
    if not original_text:
        print("Error: No original text found. Exiting.")
        return

    # Encrypt the text
    encrypted_text = encrypt_text(original_text, shift1, shift2)
    write_file("encrypted_text.txt", encrypted_text)

    # Read encrypted text from file
    encrypted_text_from_file = read_file("encrypted_text.txt")
    if not encrypted_text_from_file:
        print("Error: No encrypted text found. Exiting.")
        return

    # Decrypt the text
    decrypted_text = decrypt_text(encrypted_text_from_file, shift1, shift2)
    write_file("decrypted_text.txt", decrypted_text)

    # Verify the decryption
    if original_text == decrypted_text:
        print("Decryption successful: The texts match.")
    else:
        print("Decryption failed: The text does not match.")
        print("Original Text:")
        print(original_text[:100])  # Show first 100 characters
        print("Decrypted Text:")
        print(decrypted_text[:100])  # Show first 100 characters

if __name__ == "__main__":
    main()
