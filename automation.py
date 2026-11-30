import os, shutil
print("TASK AUTOMATION START")
open("test1.txt", "w").write("Hello")
open("photo1.jpg", "w").write("photo")
if not os.path.exists("TextFiles"):
    os.mkdir("TextFiles")
if not os.path.exists("Images"):
    os.mkdir("Images")
for file in os.listdir("."):
    if file.endswith(".txt"):
        shutil.move(file, "TextFiles/" + file)
        print(file, "-> TextFiles")
    if file.endswith(".jpg"):
        shutil.move(file, "Images/" + file)
        print(file, "-> Images")
print("Ho gaya! Sab organize ho gaya!")