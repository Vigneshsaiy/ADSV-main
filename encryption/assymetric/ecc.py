from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import os

class ECCUtil:
    @staticmethod
    def generate(file_path):
        """Generates ECC key pair, encrypts a file, and stores the encrypted data & keys."""
        with open(file_path, "rb") as file:
            file_content = file.read()

        # Generate ECC private key
        private_key = ec.generate_private_key(ec.SECP256R1())

        # Derive public key
        public_key = private_key.public_key()

        # Save keys to files
        os.makedirs("input/ecc", exist_ok=True)  # Ensure directory exists
        with open("input/ecc/ecc_private.pem", "wb") as priv_file:
            priv_file.write(private_key.private_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PrivateFormat.TraditionalOpenSSL,
                encryption_algorithm=serialization.NoEncryption()
            ))

        with open("input/ecc/ecc_public.pem", "wb") as pub_file:
            pub_file.write(public_key.public_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PublicFormat.SubjectPublicKeyInfo
            ))

        # Derive a symmetric key from ECC shared secret
        shared_key = private_key.exchange(ec.ECDH(), public_key)
        derived_key = HKDF(
            algorithm=hashes.SHA256(),
            length=32,
            salt=None,
            info=b'ecc encryption'
        ).derive(shared_key)

        # Encrypt the file content using AES-GCM with ECC-derived key
        iv = os.urandom(12)  # AES-GCM requires a 12-byte IV
        cipher = Cipher(algorithms.AES(derived_key), modes.GCM(iv))
        encryptor = cipher.encryptor()
        encrypted_data = encryptor.update(file_content) + encryptor.finalize()
        tag = encryptor.tag  # ✅ Capture the authentication tag

        # Save encrypted file (IV + Encrypted Data + Tag)
        # Ensure 'input' directory exists in the project folder
        project_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..",".."))  # Get project root directory
        input_dir = os.path.join(project_dir, "input")
        os.makedirs(input_dir, exist_ok=True)  # Create 'input' folder if not exists
        
        file_name = os.path.splitext(os.path.basename(file_path))[0]  
        hash_path = os.path.join(input_dir, f"{file_name}_ecc.hash")
        with open(hash_path, "wb") as enc_file:
            enc_file.write(iv + encrypted_data + tag)  # ✅ Store tag at the end

        return hash_path

    @staticmethod
    def verify(file_path, enc_file_path, private_key_path="input/ecc/ecc_private.pem"):
        """Decrypts the encrypted file and checks if it matches the original."""
        with open(file_path, "rb") as file:
            original_content = file.read()

        with open(enc_file_path, "rb") as enc_file:
            data = enc_file.read()
            iv, encrypted_data, tag = data[:12], data[12:-16], data[-16:]  # ✅ Extract tag

        with open(private_key_path, "rb") as key_file:
            private_key = serialization.load_pem_private_key(key_file.read(), password=None)

        # Load public key from file
        with open("input/ecc/ecc_public.pem", "rb") as pub_file:
            public_key = serialization.load_pem_public_key(pub_file.read())

        # Derive symmetric key from ECC shared secret
        shared_key = private_key.exchange(ec.ECDH(), public_key)
        derived_key = HKDF(
            algorithm=hashes.SHA256(),
            length=32,
            salt=None,
            info=b'ecc encryption'
        ).derive(shared_key)

        # Decrypt the file using AES-GCM (with IV & Tag)
        cipher = Cipher(algorithms.AES(derived_key), modes.GCM(iv, tag))
        decryptor = cipher.decryptor()
        decrypted_data = decryptor.update(encrypted_data) + decryptor.finalize()

        # Compare original and decrypted content
        return "File is intact" if decrypted_data == original_content else "File has been tampered with"
