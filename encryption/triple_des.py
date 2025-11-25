import os
from Crypto.Cipher import DES3
import hashlib

class TripleDESUtil:

    @staticmethod
    def generate(file_path):
        with open(file_path, "rb") as file:
            file_content = file.read()

        # Generate a 24-byte (192-bit) key for 3DES
        secret_key = DES3.adjust_key_parity(os.urandom(24))  
        cipher = DES3.new(secret_key, DES3.MODE_ECB)
        encrypted_data = cipher.encrypt(TripleDESUtil.pad(file_content))

        # Compute file hash
        file_hash = hashlib.sha256(file_content).hexdigest()

        # Store encrypted data and hash
        # Ensure 'input' directory exists in the project folder
        project_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))  # Get project root directory
        input_dir = os.path.join(project_dir, "input")
        os.makedirs(input_dir, exist_ok=True)  # Create 'input' folder if not exists
        
        file_name = os.path.splitext(os.path.basename(file_path))[0]  
        encrypted_path = os.path.join(input_dir, f"{file_name}_3des.hash")
        with open(encrypted_path, "wb") as file:
            file.write(encrypted_data)
            file.write(file_hash.encode())  # Store hash in the encrypted file

        return encrypted_path

    @staticmethod
    def verify(file_path, enc_file_path):
        """Check if the uploaded file matches the original encrypted version."""

        with open(file_path, "rb") as file:
            file_content = file.read()

        # Compute hash of the newly uploaded file
        new_file_hash = hashlib.sha256(file_content).hexdigest()

        # Read stored encrypted file
        with open(enc_file_path, "rb") as enc_file:
            enc_data = enc_file.read()
            stored_hash = enc_data[-64:].decode()  # Extract last 64 characters as hash

        # Compare hashes
        if new_file_hash == stored_hash:
            return "File is intact"
        else:
            return "File has been tampered with"

    @staticmethod
    def pad(data):
        """Ensure data length is a multiple of 8 for 3DES encryption."""
        while len(data) % 8 != 0:
            data += b" "
        return data
