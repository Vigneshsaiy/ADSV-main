import tkinter as tk
from utils.helpers import get_image_icon
class Title:
    def __init__(self,root):
        self.root = root
    def show_title(self):
        self.lock_icon = get_image_icon(file_path="images/lock-icon.png")
        
        self.header_label = tk.Label(
            self.root,
            text="Secure & Advanced Digital Signature Verification Tool",
            font=("Arial", 16, "bold"),
            wraplength=750,
            bg="#f8f3d9",
            fg="#504b38",
            image= self.lock_icon,
            compound="left",
            padx=10
        )
        self.header_label.place(x=20, y=20)
        
    def remove_title(self):
        self.header_label.place_forget()
        