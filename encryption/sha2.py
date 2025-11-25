import hashlib
import os
class SHA2Util:
    @staticmethod
    def generate(file_path):
        """Generates a SHA-256 hash for a given file and saves it."""
        with open(file_path, "rb") as file:
            file_content = file.read()

        file_hash = hashlib.sha256(file_content).hexdigest()

        # Ensure 'input' directory exists in the project folder
        project_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))  # Get project root directory
        input_dir = os.path.join(project_dir, "input")
        os.makedirs(input_dir, exist_ok=True)  # Create 'input' folder if not exists
        
        file_name = os.path.splitext(os.path.basename(file_path))[0]  
        hash_path = os.path.join(input_dir, f"{file_name}_sha2.hash")
        with open(hash_path, "w") as file:
            file.write(file_hash)

        return hash_path

    @staticmethod
    def verify(file_path, hash_file_path):
        """Verifies if the SHA-256 hash of the file matches the stored hash."""
        with open(file_path, "rb") as file:
            file_content = file.read()

        computed_hash = hashlib.sha256(file_content).hexdigest()

        with open(hash_file_path, "r") as file:
            stored_hash = file.read().strip()

        return "File is intact" if computed_hash == stored_hash else "File has been tampered with"
