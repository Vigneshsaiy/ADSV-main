import tkinter as tk
from tkinter import messagebox
from encryption.aes import AESUtil
from utils.helpers import get_image_icon
class TechniqueView:
    def __init__(self, root):
        self.root = root
        self.settings_icon = get_image_icon("images/settings-icon.png")
        self.dot_icon = get_image_icon("images/dot-icon.png",dim=(18,18))
        self.key_icon = get_image_icon("images/key-icon.png")
        

    def show_techniques_selection(self, update_ui_for_technique):
        """Displays step 2 instructions and technique selection dropdown."""
        # **Step 2 Instruction Label**
        self.step_label = tk.Label(
            self.root,
            text="Step 2: Choose Your Security Technique",
            font=("Arial", 14, "bold"),
            bg="#f8f3d9",  # Light blue background
            fg="#504b38",  # Dark blue text
            padx=10, pady=5,
            image= self.settings_icon,
            compound='left',            
        )
        
        # **Instruction Labels with Image Bullets**
        self.info_1 = tk.Label(self.root,
                               text="Select a technique to encrypt & verify your file.", 
                               image=self.dot_icon,
                               bg="#f8f3d9", fg="#504b38", 
                               font=("Arial", 10),
                               compound='left',
                               justify="left",
                               padx=10
                               )


        self.info_2 = tk.Label(self.root,
                               text="Some techniques provide stronger security than others.",
                               image=self.dot_icon, 
                               bg="#f8f3d9",
                               font=("Arial", 10), 
                               fg="#504b38", 
                               compound='left',
                               padx=10
                               )

        self.info_3 = tk.Label(self.root,
                               image=self.dot_icon,
                               text="Choose wisely based on your security needs!", 
                               font=("Arial", 10), bg="#f8f3d9", fg="#504b38",
                               compound='left',
                               padx=10
                               )

        # **Security Technique Label**
        self.technique_label = tk.Label(
            self.root,
            text="Select a Security Technique:",
            font=("Arial", 12, "bold"),
            bg="#f8f3d9",
            fg="#504b38",
            image=self.key_icon,
            compound='left',
            padx=10
        )

        # **Technique Options (With Icons)**
        self.technique_option = tk.StringVar()
        self.technique_option.set("AES")  # Default selection

        self.technique_menu = tk.OptionMenu(
            self.root,
            self.technique_option,
            *self.format_options([
            "AES", "DES", "3DES", "RC4","BlowFish","TwoFish", # Symmetric keys
            "RSA","ECC","DSA", # Asymmetric keys
            "ECDSA",
            "MD5","SHA1","SHA2","SHA3","BLAKE2",
            "Diffie-Hellman","ECDH","kyber",
            "SALSA20","ChaCha20",
            "HQC","ML-DSA","ML-KEM","FALCON","SLH-DSA"
        ])
        )

        self.technique_menu.configure(
            font=("Arial", 11, "bold"),
            bg="#f8f3d9",
            fg="#333",
            width=20
        )
        
        # **Trigger UI Update on Change**
        self.technique_option.trace("w", update_ui_for_technique)

        # **Positioning Elements**
        self.step_label.place(x=20, y=20)
        # **List with Bullet Icons**
        self.info_1.place(x=40, y=60)
        self.info_2.place(x=40, y=80)
        self.info_3.place(x=40, y=100)
        self.technique_label.place(x=200, y=190)
        self.technique_menu.place(x=150, y=220, relwidth=0.45)
        # Force dropdown items to match the menu bar width
        self.technique_menu["menu"].config(font=("Arial",11,'bold'),bg="#f8f3d9")
        
    def format_options(self, options):
        """Formats options to ensure they are all the same width."""
        max_width = 70  # **Adjust width as needed**
        return ["{:<{}}".format(opt, max_width) for opt in options]
    
    def get_selected_technique(self):
        """Get the selected technique without extra spaces."""
        selected_technique = self.technique_option.get().strip()
        print("Selected Technique:", selected_technique)  # Only 'AES', 'DES', etc.
        return selected_technique  # Use this clean value in your logic

    def remove_technique_selection(self):
        """Removes the technique selection UI."""
        self.step_label.place_forget()
        self.info_1.place_forget()
        self.info_2.place_forget()
        self.info_3.place_forget()
        self.technique_label.place_forget()
        self.technique_menu.place_forget()
