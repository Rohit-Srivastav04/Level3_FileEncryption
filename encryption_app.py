# File Encryption/Decryption Program
# Using Fernet for file encryption/decryption

from cryptography.fernet import Fernet
import os

KEY_FILE = "encryption_key.key"
ENCRYPTED_FILE = "encrypted_file.txt"
DECRYPTED_FILE = "decrypted_file.txt"

# Main function first
def encryption_app():
    while True:
        print("\nFile Encryption/Decryption")
        print("1. Encrypt a File")
        print("2. Decrypt a File")
        print("3. Exit")
        
        try:
            choice = int(input("Enter choice (1-3): "))
            if choice == 1:
                input_file = input("Enter file path to encrypt: ")
                encrypt_file(input_file)
            elif choice == 2:
                decrypt_file()
            elif choice == 3:
                print("Exiting. Goodbye!")
                break
            else:
                print("Invalid choice!")
        except ValueError:
            print("Enter a valid number!")

# Tried this but it didn't work for binary key
# with open(KEY_FILE, 'w') as key_file:
#     key_file.write(key)

def generate_key():
    key = Fernet.generate_key()
    with open(KEY_FILE, 'wb') as key_file:
        key_file.write(key)
    print("Key generated!")
    return key

# Encrypt function
def encrypt_file(input_file):
    if not os.path.exists(input_file):
        print("File not found!")
        return
    
    key = load_key()
    fernet = Fernet(key)
    
    # Wrong way, caused encoding issues
    # file_data = open(input_file, 'r').read()
    
    with open(input_file, 'rb') as file:
        file_data = file.read()
    
    encrypted_data = fernet.encrypt(file_data)
    
    with open(ENCRYPTED_FILE, 'wb') as file:
        file.write(encrypted_data)
    print("File encrypted!")

def load_key():
    if not os.path.exists(KEY_FILE):
        return generate_key()
    with open(KEY_FILE, 'rb') as key_file:
        return key_file.read()

# Decrypt function
def decrypt_file():
    if not os.path.exists(ENCRYPTED_FILE):
        print("Encrypted file not found!")
        return
    
    key = load_key()
    fernet = Fernet(key)
    
    with open(ENCRYPTED_FILE, 'rb') as file:
        encrypted_data = file.read()
    
    try:
        decrypted_data = fernet.decrypt(encrypted_data)
        with open(DECRYPTED_FILE, 'wb') as file:
            file.write(decrypted_data)
        print("File decrypted!")
    except:
        print("Decryption error!")

# Test line, commented out
# print("Testing decrypt")

if __name__ == "__main__":
    encryption_app()