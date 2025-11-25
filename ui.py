import tkinter as tk
from tkinter import filedialog,messagebox
import tkinter as tk
from tkinter import filedialog,messagebox
from encryption import AESUtil,DESUtil,RC4Util,TripleDESUtil,BlowfishUtil,TwofishUtil,SHA1Util,SHA2Util,RSAUtil,ECCUtil,DSAUtil,ECDSAUtil

from encryption import MD5Util,SHA3Util,BLAKE2Util,Salsa20Util,ChaCha20Util,DiffieHallmanUtil,ECDHUtil,KyberUtil,HQCUtil,MLDSAUtil,MLKEMUtil,FALCONUtil,SLHDSAUtil

import os
from components.title import Title
from components.description import Description
from components.file_upload import FileUpload
from components.listing import ListingEncContent
from components.technique_view import TechniqueView
from components.step_3 import Step3
from utils.helpers import get_image_icon

class CryptoTool:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Digital Signature Verification Tool")
        self.root.geometry("800x800")
        self.root.configure(bg="#f8f3d9")
        self.file_path = None
        
        self.warning_icon = get_image_icon('images/warning-icon.png',dim=(18,18))
        self.success_icon = get_image_icon('images/success-icon.png',dim=(18,18))
        
        
        # Title
        self.title = Title(self.root)
        self.title.show_title()
        
        # Description
        self.description = Description(self.root)
        self.description.show_description()
        
        # **File Selection Section**
        self.file_selection = FileUpload(self.root)
        self.file_selection.show_file_upload(upload_file=self.upload_file)
        
        
        self.listing = ListingEncContent(self.root)
        self.listing.show_listing()
        
        
        

        self.view_technique = TechniqueView(self.root)
        
        self.file_status_label = tk.Label(self.root, text="", font=("Arial", 10, "italic"), bg="#f8f3d9", fg="black")
        self.file_status_label.place(x=40, y=220)
        
        # **Change File Button (Initially Hidden)**
        self.change_file_button = tk.Button(
            root, text="🔄 ", font=("Arial", 10, "bold"),
            bg="#e74c3c", fg="white", padx=10, pady=5
        )
        
        self.go_to_step_2 = tk.Button(
            root, text="🔄 ", font=("Arial", 10, "bold"),
            bg="#e74c3c", fg="white", padx=10, pady=5
        )
        
        self.step_3 = Step3(self.root)
        
        self.technique_methods = {
            # Assymetric keys
            "AES" : (self.generate_encryption,self.verify_encryption),
            "DES": (self.generate_encryption,self.verify_encryption),
            "3DES": (self.generate_encryption,self.verify_encryption),
            "RC4": (self.generate_encryption,self.verify_encryption),
            "BlowFish": (self.generate_encryption,self.verify_encryption),
            "TwoFish": (self.generate_encryption,self.verify_encryption),  
            
            # Symmetric keys
            "RSA": (self.generate_encryption,self.verify_encryption), 
            "ECC": (self.generate_encryption,self.verify_encryption),            
            
            # DSA
            "DSA": (self.generate_encryption,self.verify_encryption),   
            "ECDSA": (self.generate_encryption,self.verify_encryption),    
            
            # Hash functions
            "MD5": (self.generate_encryption,self.verify_encryption),     
            "SHA1": (self.generate_encryption,self.verify_encryption), 
            "SHA2": (self.generate_encryption,self.verify_encryption),   
            "SHA3": (self.generate_encryption,self.verify_encryption),            
            "BLAKE2": (self.generate_encryption,self.verify_encryption),
            
            # Key Exchnage algorithm
            "Diffie-Hellman":(self.generate_encryption,self.verify_encryption),
            "ECDH":(self.generate_encryption,self.verify_encryption),
            "kyber":(self.generate_encryption,self.verify_encryption),
            
            
            
            # Stream ciphers
            "SALSA20": (self.generate_encryption,self.verify_encryption),      
            "ChaCha20": (self.generate_encryption,self.verify_encryption),  

            "HQC": (self.generate_encryption,self.verify_encryption),
            "ML-DSA": (self.generate_encryption,self.verify_encryption),
            "ML-KEM":(self.generate_encryption,self.verify_encryption),
            "FALCON":(self.generate_encryption,self.verify_encryption),
            "SLH-DSA":(self.generate_encryption,self.verify_encryption),


        }
        self.selected_file_name = tk.Label(
                self.root,
                text="",
                fg="#26760d",
                bg="#f8f3d9",
                font=("Arial", 12, "bold"),)
        
        self.wip = tk.Label(
                    self.root,
                    text="Work In Progress...",
                    font=("Arial", 16, "bold"),
                    wraplength=750,
                    bg="#f8f3d9",
                    fg="#504b38",
                    compound="left",
                    padx=10
                )
        
        self.result_label = tk.Label(self.root, text="", font=("Arial", 12, "bold"), bg="#f8f3d9")
        
        self.SUPPORTED_TECHNIQUES = {
            # Symmetric keys (6)
            "AES": AESUtil,
            "DES": DESUtil,
            "3DES": TripleDESUtil,
            "RC4": RC4Util,
            "BlowFish": BlowfishUtil,
            "TwoFish": TwofishUtil,
            
            # Asymmetric keys (2)
            "RSA": RSAUtil,
            "ECC": ECCUtil,
            
            # Digital Signature keys (2)
            "DSA": DSAUtil,
            "ECDSA": ECDSAUtil,
            
            # Hash Functions (5)
            "MD5": MD5Util,
            "SHA1": SHA1Util,
            "SHA2": SHA2Util,
            "SHA3": SHA3Util,
            "BLAKE2":BLAKE2Util,
            
            # Key exchange algorithms (3)
            "Diffie-Hellman":DiffieHallmanUtil,
            "ECDH": ECDHUtil,
            "kyber": KyberUtil,
            
            # Stream Ciphers (2)
            "SALSA20":Salsa20Util,
            "ChaCha20":ChaCha20Util,

            "HQC": HQCUtil,
            "ML-DSA":MLDSAUtil,
            "ML-KEM":MLKEMUtil,
            "FALCON": FALCONUtil,
            "SLH-DSA":SLHDSAUtil,
        }
        
    def step_1(self):
        self.title.show_title()
        self.description.show_description()
        self.file_selection.show_file_upload(upload_file=self.upload_file)
        self.listing.show_listing()
        
        self.view_technique.remove_technique_selection()
        self.change_file_button.place_forget()
        self.file_status_label.place_forget()
        self.selected_file_name.place_forget()
        self.wip.place_forget()
        self.step_3.hide_step_3()
        self.result_label.place_forget()
        self.go_to_step_2.place_forget()

        
    def step_2(self):
        self.view_technique.show_techniques_selection(self.update_ui_for_technique)
        if self.file_path is not None:
            file_name = os.path.basename(self.file_path)
            self.file_status_label.config(
                text="Selected File:",
                font=("Arial", 12, "bold"),
            )
            self.selected_file_name.config(text=f"{file_name}")
            self.selected_file_name.place(x=130,y=150)
            self.file_status_label.place(x=20, y=150)
            self.listing.show_listing()
            
            
            self.change_file_button.config(text="Back", font=("Arial", 11, "bold"),command=self.step_1)
            self.change_file_button.place(x=700, y=550, relwidth=0.1)
            
            self.hide_step_1()
            self.step_3.hide_step_3()
            self.wip.place_forget()
            self.result_label.place_forget()
            self.go_to_step_2.place_forget()
            
    
    def hide_step_1(self):
        self.title.remove_title()
        self.description.remove_description()
        self.file_selection.remove_file_upload()
        
    def hide_step_2(self):
        self.view_technique.remove_technique_selection()
        self.file_status_label.place_forget()
        
            

    def upload_file(self):
        self.file_path = filedialog.askopenfilename(filetypes=[("All Files", "*.*")])
        
        if self.file_path:
            # Show technique selection UI
            self.step_2()
            self.listing.show_listing()
            
        else:
            self.file_status_label.config(
                text="No file selected",
                fg="#e74c3c",
                font=("Arial", 12, "bold")
            )
            self.file_status_label.place(x=20, y=60)
        
        
    def update_ui_for_technique(self,*args):
        if self.file_path is not None:
            technique = self.view_technique.get_selected_technique()
            
            generate_func, verify_func = self.technique_methods.get(technique,(None,None))
            
            if generate_func and verify_func:
                self.step_3.show_step_3(selected_technique=technique,gen_func=generate_func,verify_func=verify_func)
            else:
               self.wip.place(x=100,y=200)                
            
            self.hide_step_2()
            self.listing.remove_listing()
            self.selected_file_name.place_forget()
            self.change_file_button.config(command=self.step_1,text="Upload New")
            self.change_file_button.place(x=600, y=550,relwidth=0.2)
            
        
    def generate_encryption(self):
        if not self.file_path:
            messagebox.showerror("Error", "Please upload a file first.")
        
        technique = self.view_technique.get_selected_technique()

        print(technique)
        
        if technique not in self.SUPPORTED_TECHNIQUES:
            self.result_label.config(text="❌ Unsupported technique selected.", fg="red")
            return
        
        encryption_util = self.SUPPORTED_TECHNIQUES[technique]
        
        encryption_util.generate(self.file_path)
        self.result_label.config(text="The file is encrypted", fg="green",image=self.success_icon, compound='left',padx=10)
        self.result_label.place(x=300, y=250)

    def decrypt_encryption(self):
        if not self.file_path:
            messagebox.showerror("Error", "Please upload a file first.")
            return

        technique = self.view_technique.get_selected_technique()

        if technique not in self.SUPPORTED_TECHNIQUES:
            self.result_label.config(text="❌ Unsupported technique selected.", fg="red")
            return

        decryption_util = self.SUPPORTED_TECHNIQUES[technique]

        # Build the encrypted file path
        file_name = os.path.splitext(os.path.basename(self.file_path))[0]
        enc_file_name = f"{file_name}_encrypted.bin"
        enc_file_path = os.path.join(os.getcwd(), "input", enc_file_name)

        if not os.path.exists(enc_file_path):
            messagebox.showerror("Error", f"Encrypted file not found: {enc_file_name}")
            return

        try:
            # 🔑 Call the decryption method from the specific encryption utility
            if hasattr(decryption_util, "decrypt"):
                decrypted_file_path = decryption_util.decrypt(enc_file_path)
                self.result_label.config(
                    text=f"{technique} Decryption Successful ✅\nSaved at: {decrypted_file_path}",
                    fg="green",
                    image=self.success_icon,
                    compound="left",
                    padx=10,
                    justify="left"
                )
            else:
                self.result_label.config(
                    text=f"⚠️ {technique} does not support decryption operation.",
                    fg="orange"
                )
        except Exception as e:
            self.result_label.config(
                text=f"❌ Decryption Failed: {str(e)}",
                fg="red",
                image=self.warning_icon,
                compound="left"
            )

        self.result_label.place(x=200, y=250)

            
    def verify_encryption(self):
        if not self.file_path:
            messagebox.showerror("Error","Please upload a file first")
            
        technique = self.view_technique.get_selected_technique()
        
        if technique not in self.SUPPORTED_TECHNIQUES:
            self.result_label.config(text="❌ Unsupported technique selected.", fg="red")
            return

        algorithm = technique.lower()
        file_name=  os.path.splitext(os.path.basename(self.file_path))[0]
        hash_file_name = f"{file_name}_{algorithm}.hash"
        hash_file_path = os.path.join(os.getcwd(),"input",hash_file_name)
        
        print(hash_file_path)
        
        if not os.path.exists(hash_file_path):
            self.result_label.config(text="❌", fg="red")
            self.result_label.place(x=240, y=250)
            
            return
        
        verification_util = self.SUPPORTED_TECHNIQUES[technique]
        result = verification_util.verify(self.file_path,hash_file_path)
        
        if result == "File is intact":
            self.result_label.config(text=f"{technique} Verification Successful", fg="green", image=self.success_icon, compound='left', padx=10)
            self.result_label.place(x=240, y=250)
        else:
            self.result_label.config(text=f"{technique} File Tampered!", fg="red", image=self.warning_icon, compound='left', padx=10)
            self.result_label.place(x=300, y=250)
            
            


    
    
        