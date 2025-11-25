import tkinter as tk
from utils.helpers import get_image_icon
class ListingEncContent:
    def __init__(self,root):
        self.root = root
        self.gaurd_icon = get_image_icon(file_path='images/gaurd-icon.png')
        self.dot_icon = get_image_icon(file_path="images/dot-icon.png",dim=(20,20))
        
        
    def show_listing(self):
        self.techniques_label_desc = tk.Label(
            self.root, text="Supported Encryption & Hashing Techniques", font=("Arial", 13, "bold"),
            bg="#f8f3d9", fg="#504b38",image=self.gaurd_icon,compound="left",padx=10
        )
        self.techniques_label_desc.place(x=20, y=310)
        

        # Load dot icon (assuming get_image_icon loads the image properly)

        # **Encryption Algorithms**
        self.enc_label = tk.Label(self.root, text="Encryption Algorithms:", font=("Arial", 11, "bold"), bg="#f8f3d9", fg="#000")
        self.enc_label.place(x=40, y=350)

        self.enc1 = tk.Label(self.root, text="AES (Advanced Encryption Standard)", font=("Arial", 11), 
                            image=self.dot_icon, compound="left", padx=10, bg="#f8f3d9", fg="#000")
        self.enc1.place(x=40, y=380)

        self.enc2 = tk.Label(self.root, text="DES (Data Encryption Standard)", font=("Arial", 11), 
                            image=self.dot_icon, compound="left", padx=10, bg="#f8f3d9", fg="#000")
        self.enc2.place(x=40, y=410)

        self.enc3 = tk.Label(self.root, text="3DES (Triple DES)", font=("Arial", 11), 
                            image=self.dot_icon, compound="left", padx=10, bg="#f8f3d9", fg="#000")
        self.enc3.place(x=40, y=440)

        self.enc4 = tk.Label(self.root, text="RC4 (Rivest Cipher 4)", font=("Arial", 11), 
                            image=self.dot_icon, compound="left", padx=10, bg="#f8f3d9", fg="#000")
        self.enc4.place(x=40, y=470)

        self.enc5 = tk.Label(self.root, text="BlowFish", font=("Arial", 11), 
                            image=self.dot_icon, compound="left", padx=10, bg="#f8f3d9", fg="#000")
        self.enc5.place(x=40, y=500)

        self.enc6 = tk.Label(self.root, text="TwoFish", font=("Arial", 11), 
                            image=self.dot_icon, compound="left", padx=10, bg="#f8f3d9", fg="#000")
        self.enc6.place(x=40, y=530)

        # **Hashing Algorithms**
        self.hash_label = tk.Label(self.root, text="Hashing Algorithms:", font=("Arial", 11, "bold"), bg="#f8f3d9", fg="#000")
        self.hash_label.place(x=400, y=350)

        self.hash1 = tk.Label(self.root, text="SHA1 (Secure Hash Algorithm 1)", font=("Arial", 11), 
                            image=self.dot_icon, compound="left", padx=10, bg="#f8f3d9", fg="#000")
        self.hash1.place(x=390, y=380)

        self.hash2 = tk.Label(self.root, text="SHA2 (Secure Hash Algorithm 2)", font=("Arial", 11), 
                            image=self.dot_icon, compound="left", padx=10, bg="#f8f3d9", fg="#000")
        self.hash2.place(x=390, y=410)
        
    def remove_listing(self):
        self.techniques_label_desc.place_forget()
        self.enc_label.place_forget()
        self.enc1.place_forget()
        self.enc2.place_forget()
        self.enc3.place_forget()
        self.enc4.place_forget()
        self.enc5.place_forget()
        self.enc6.place_forget()
        self.hash_label.place_forget()
        self.hash1.place_forget()
        self.hash2.place_forget()