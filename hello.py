from PIL import Image
img = Image.open("encrypted.png")
pixels = list(img.getdata())
print(pixels[:10])  # print first 10 pixel