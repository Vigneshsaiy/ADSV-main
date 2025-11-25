from PIL import Image,ImageTk
def get_image_icon(file_path,dim=(24,24)):
    file_icon = Image.open(file_path)
    file_icon = file_icon.resize(dim)
    return ImageTk.PhotoImage(file_icon)