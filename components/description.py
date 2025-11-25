import tkinter as tk

from utils.helpers import get_image_icon
class Description:
    def __init__(self,root):
        self.root = root
        
    def show_description(self):
         # **Description Header**
        self.description_label = tk.Label(
            self.root,
            text="This tool helps you verify file integrity and prevent tampering using cryptographic techniques.",
            font=("Arial", 11),
            wraplength=600,
            justify="left",
            bg="#f8f3d9",
            fg="#000"
        )
        self.description_label.place(x=40, y=80)

        # Load check icon (assuming get_image_icon loads the image properly)
        self.check_icon = get_image_icon(file_path="images/check-icon.png",dim=(20,20))

        # **Bullet Points with Icons**
        self.bullet1 = tk.Label(
            self.root, text="Select a file to analyze", font=("Arial", 11),
            image=self.check_icon, compound="left", padx=10, bg="#f8f3d9", fg="#000"
        )
        self.bullet1.place(x=40, y=110)

        self.bullet2 = tk.Label(
            self.root, text="Choose a hashing or encryption technique", font=("Arial", 11),
            image=self.check_icon, compound="left", padx=10, bg="#f8f3d9", fg="#000"
        )
        self.bullet2.place(x=40, y=140)

        self.bullet3 = tk.Label(
            self.root, text="Generate a digital signature for verification", font=("Arial", 11),
            image=self.check_icon, compound="left", padx=10, bg="#f8f3d9", fg="#000"
        )
        self.bullet3.place(x=40, y=170)

        self.bullet4 = tk.Label(
            self.root, text="Compare signatures to detect modifications", font=("Arial", 11),
            image=self.check_icon, compound="left", padx=10, bg="#f8f3d9", fg="#000"
        )
        self.bullet4.place(x=40, y=200)
        
    def remove_description(self):
        self.description_label.place_forget()
        self.bullet1.place_forget()
        self.bullet2.place_forget()
        self.bullet3.place_forget()
        self.bullet4.place_forget()
        