import os
import hashlib
from Crypto.Cipher import ChaCha20

class ChaCha20Util:

    @staticmethod
    def generate(file_path):
        """Encrypts the file using ChaCha20 and stores the encrypted file with its hash."""
        with open(file_path, "rb") as file:
            file_content = file.read()

        # Generate a 256-bit (32-byte) secret key and a 12-byte nonce
        secret_key = os.urandom(32)
        nonce = os.urandom(12)
        cipher = ChaCha20.new(key=secret_key, nonce=nonce)
        encrypted_data = cipher.encrypt(file_content)

        # Compute SHA-256 hash of the original file
        file_hash = hashlib.sha256(file_content).hexdigest()

        # Store encrypted data, nonce, and hash
        # Ensure 'input' directory exists in the project folder
        project_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..",".."))  # Get project root directory
        input_dir = os.path.join(project_dir, "input")
        os.makedirs(input_dir, exist_ok=True)  # Create 'input' folder if not exists
        
        file_name = os.path.splitext(os.path.basename(file_path))[0]  
        encrypted_path = os.path.join(input_dir, f"{file_name}_chacha20.hash")
        with open(encrypted_path, "wb") as file:
            file.write(nonce)  # Store nonce at the beginning
            file.write(encrypted_data)
            file.write(file_hash.encode())  # Store hash at the end

        return encrypted_path

    @staticmethod
    def verify(file_path, enc_file_path):
        """Checks if the uploaded file matches the original encrypted version."""
        with open(file_path, "rb") as file:
            file_content = file.read()

        # Compute SHA-256 hash of the uploaded file
        new_file_hash = hashlib.sha256(file_content).hexdigest()

        # Read stored encrypted file
        with open(enc_file_path, "rb") as enc_file:
            enc_data = enc_file.read()
            stored_hash = enc_data[-64:].decode()  # Extract last 64 characters as the hash

        # Compare hashes
        if new_file_hash == stored_hash:
            return "File is intact"
        else:
            return "File has been tampered with"

