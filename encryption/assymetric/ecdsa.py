from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
import hashlib
import os

class ECDSAUtil:
    @staticmethod
    def generate(file_path):
        """Generates RSA key pair, encrypts a file, and stores the encrypted data & keys."""
        with open(file_path, "rb") as file:
            file_content = file.read()

        # Generate RSA key pair
        key = RSA.generate(2048)
        private_key = key.export_key()
        public_key = key.publickey().export_key()

        # Save keys to files
        with open("input/private_ecdsa.pem", "wb") as priv_file:
            priv_file.write(private_key)
        with open("input/public_ecdsa.pem", "wb") as pub_file:
            pub_file.write(public_key)

        # Encrypt file content using the public key
        cipher = PKCS1_OAEP.new(RSA.import_key(public_key))
        encrypted_data = cipher.encrypt(file_content)

        # Save encrypted file
        # Ensure 'input' directory exists in the project folder
        project_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..",".."))  # Get project root directory
        input_dir = os.path.join(project_dir, "input")
        os.makedirs(input_dir, exist_ok=True)  # Create 'input' folder if not exists
        
        file_name = os.path.splitext(os.path.basename(file_path))[0]  
        hash_path = os.path.join(input_dir, f"{file_name}_ecdsa.hash")
        with open(hash_path, "wb") as enc_file:
            enc_file.write(encrypted_data)

        return hash_path

    @staticmethod
    def verify(file_path, enc_file_path):
        """Decrypts the encrypted file and checks if it matches the original."""
        with open(file_path, "rb") as file:
            original_content = file.read()

        with open(enc_file_path, "rb") as enc_file:
            encrypted_data = enc_file.read()

        with open("input/private_ecdsa.pem", "rb") as key_file:
            private_key = RSA.import_key(key_file.read())

        # Decrypt the data
        cipher = PKCS1_OAEP.new(private_key)
        decrypted_data = cipher.decrypt(encrypted_data)

        # Compare original and decrypted content
        return "File is intact" if decrypted_data == original_content else "File has been tampered with"
