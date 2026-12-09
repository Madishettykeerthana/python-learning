from PIL import Image,ImageFilter
img = Image.open(r"D:\python basics\photo.jpg")
print("WELCOME TO PHOTO EDITOR")
print("1. Resize")
print("2. Rotate")
print("3. Grayscale")
print("4. Blur")
choice = int(input("Enter a number"))
if choice == 1:
    print("Resize selected")
    resized_img = img.resize((800,600))
    resized_img.save("resized_photo.jpg")
elif choice == 2:
    print("Rotate selected")
    rotated_img = img.rotate(90)
    rotated_img.save("rotated_photo.jpg")
elif choice == 3 :
    print("Grayscale selected")
    gray_img = img.convert("L")
    gray_img.save("grayscale_photo.jpg")
elif choice == 4 :
    print("Blur selected")
    blurred_img = img.filter(ImageFilter.BLUR)
    blurred_img.save("blurred_photo.jpg")
else :
    print("Invalid choice")

