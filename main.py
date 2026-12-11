import tkinter as tk 
import time 
from PIL import Image, ImageTk

#main window 
root = tk.Tk()
root.title("Photo Slideshow Album")
root.geometry("1000x1000")

#list of image
image_paths = [
    r"c:/Users/Naim/Desktop/images/najmul01.jpeg",
    r"c:/Users/Naim/Desktop/images/najmul02.jpeg" ,
    r"c:/Users/Naim/Desktop/images/najmul03.jpeg",
    r"c:/Users/Naim/Desktop/images/najmul04.jpeg",
    r"c:/Users/Naim/Desktop/images/najmul05.jpeg",
    r"c:/Users/Naim/Desktop/images/najmul06.jpeg",
    r"c:/Users/Naim/Desktop/images/najmul07.jpeg",
    r"c:/Users/Naim/Desktop/images/najmul08.jpeg",
    r"c:/Users/Naim/Desktop/images/najmul09.jpeg"

] 


image_size = (700 , 700)
images =[]
for path in image_paths :
    img = Image.open(path)
    img = img.resize(image_size)
    images.append(img)


#convert image to tkinter compatible image 

final_image = []
for img in images :
    photo = ImageTk.PhotoImage(img)
    final_image.append(photo)

#Label widget to keep photo

image_label = tk.Label(root)
image_label.pack(pady = 30)

# Slideshow function
def start_slideshow():
    for photo in final_image:
        image_label.config(image = photo)
        image_label.image = photo
        root.update()
        time.sleep(2)


# button 

play_button = tk.Button(
    root ,
    text = "Play the slideshow" ,
    font =("Arial" , 17),
    command = start_slideshow
)
play_button.pack(pady = 40)

root.mainloop()