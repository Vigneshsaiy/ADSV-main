import os
import hashlib

class SHA3Util:

    @staticmethod
    def generate(file_path):
        """Generates a SHA3-256 hash for the file and saves it in a .hash file."""
        with open(file_path, "rb") as file:
            file_content = file.read()

        # Compute file hash using SHA3-256
        file_hash = hashlib.sha3_256(file_content).hexdigest()

        # Store hash
        # Ensure 'input' directory exists in the project folder
        project_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..",".."))  # Get project root directory
        input_dir = os.path.join(project_dir, "input")
        os.makedirs(input_dir, exist_ok=True)  # Create 'input' folder if not exists
        
        file_name = os.path.splitext(os.path.basename(file_path))[0]  
        hash_path = os.path.join(input_dir, f"{file_name}_sha3.hash")
        with open(hash_path, "w") as hash_file:
            hash_file.write(file_hash)  # Store hash in a separate file

        return hash_path

    @staticmethod
    def verify(file_path, hash_file_path):
        """Checks if the uploaded file matches the original SHA3-256 hash."""

        with open(file_path, "rb") as file:
            file_content = file.read()

        # Compute new file hash using SHA3-256
        new_file_hash = hashlib.sha3_256(file_content).hexdigest()

        # Read stored hash
        with open(hash_file_path, "r") as hash_file:
            stored_hash = hash_file.read().strip()

        # Compare hashes
        if new_file_hash == stored_hash:
            return "File is intact"
        else:
            return "File has been tampered with"
