import tkinter as tk
from utils.helpers import get_image_icon
class FileUpload:
    def __init__(self,root):
        self.root = root
        
    def show_file_upload(self,upload_file):
        self.file_icon = get_image_icon(file_path="images/file-icon.png")
        
        self.file_label = tk.Label(
            self.root, text="Select a File:", font=("Arial", 12, "bold"), bg="#f8f3d9", fg="#504b38",image=self.file_icon,compound="left",padx=5
        )
        self.file_label.place(x=160, y=260)

        self.browse_button = tk.Button(
            self.root, text="Choose File", font=("Arial", 10, "bold"),
            command=upload_file, bg="#504b38", fg="white", padx=15, pady=7
        )
        self.browse_button.place(x=340, y=250, width=200)

        self.file_status_label = tk.Label(self.root, text="", font=("Arial", 10, "italic"), bg="#f8f3d9", fg="#26760d")
        self.file_status_label.place(x=40, y=220)

        
    def remove_file_upload(self):
        self.file_label.place_forget()
        self.browse_button.place_forget()
        self.file_status_label.place_forget()