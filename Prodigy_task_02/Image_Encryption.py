
from PIL import Image

def encrypt_image(input_path, output_path, key):
    img = Image.open(input_path).convert("RGB")

    pixels = img.load()

    for i in range(img.width):
        for j in range(img.height):

            r, g, b = pixels[i, j]

            r = r ^ key
            g = g ^ key
            b = b ^ key

            pixels[i, j] = (r, g, b)

    img.save(output_path)
    print("Image encrypted successfully!")


def decrypt_image(input_path, output_path, key):
    img = Image.open(input_path).convert("RGB")

    pixels = img.load()

    for i in range(img.width):
        for j in range(img.height):

            r, g, b = pixels[i, j]

            r = r ^ key
            g = g ^ key
            b = b ^ key

            pixels[i, j] = (r, g, b)

    img.save(output_path)
    print("Image decrypted successfully!")


print("IMAGE ENCRYPTION TOOL")
print("1. Encrypt Image")
print("2. Decrypt Image")

choice = input("Enter your choice: ")

input_path = input("Enter image path: ")
output_path = input("Enter output image path: ")
key = int(input("Enter encryption key (0-255): "))

if 0 <= key <= 255:

    if choice == "1":
        encrypt_image(input_path, output_path, key)

    elif choice == "2":
        decrypt_image(input_path, output_path, key)

    else:
        print("Invalid choice!")

else:
    print("Key must be between 0 and 255!")
