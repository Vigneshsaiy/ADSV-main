import tkinter as tk
from utils.helpers import get_image_icon
class Step3:
    def __init__(self,root):
        self.root = root
        self.settings_icon = get_image_icon("images/settings-icon.png")
        # **Buttons for Actions (Initially Hidden)**
        self.action_label = tk.Label(root, text="", bg="#f8f3d9", font=("Helvetica", 14))
        self.action_button = tk.Button(
            root, text="", font=("Helvetica", 14, "bold"), bg="#e74c3c", fg="white", padx=10, pady=5
        )

        self.verify_label = tk.Label(root, text="", bg="#f8f3d9", font=("Helvetica", 14))
        self.verify_button = tk.Button(
            root, text="", font=("Helvetica", 14, "bold"), bg="#4CAF50", fg="white", padx=10, pady=5
        )
    def show_step_3(self,selected_technique,gen_func,verify_func):
        # **Step 2 Instruction Label**
        self.step_label = tk.Label(
            self.root,
            text="Step 3: Generate & Verify Your Secure File",
            font=("Arial", 14, "bold"),
            bg="#f8f3d9",  # Light blue background
            fg="#504b38",  # Dark blue text
            padx=10, pady=5,
            image= self.settings_icon,
            compound='left',            
        )
        self.action_label.config(text=f"Encrypt the file using {selected_technique} encryption.")
        self.action_label.place(x=60,y=150)
        
        self.action_button.config(text=f"Generate {selected_technique} Encryption",command=gen_func)
        self.action_button.place(x=100,y=180)
        
        self.verify_label.config(text=f"Verify the file using {selected_technique} encryption.")
        self.verify_label.place(x=450,y=150)
        
        self.verify_button.config(text=f"Verify {selected_technique} Encryption",command=verify_func)
        self.verify_button.place(x=500,y=180)
        
        self.step_label.place(x=20, y=20)
    
    def hide_step_3(self):
        self.action_label.place_forget()
        self.action_button.place_forget()
        self.verify_label.place_forget()
        self.verify_button.place_forget()