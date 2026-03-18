import cv2
import numpy as np
massage = "UJJAWAL"
binary = ''.join(format(ord(c), '08b') for c in massage)
#2. binary - RGB color
colors = []
for i in range(0, len(binary), 3):
    r = int(binary[i], 2) * 255 if i < len(binary) else 0
    g = int(binary[i+1], 2)* 255 if i+1 < len(binary) else 0
    b = int(binary[i+2], 2) * 255 if i+2 < len(binary) else 0
    colors.append([r,g,b])

#3 create image of colors 
img = np.zeros((100, len(colors)*100, 3),
dtype=np.uint8)
for idx, color in enumerate(colors):
        img[:, idx*100:(idx+1)*100] = color
cv2.imwrite("encrypted.png",img)

#decrypt back 
dec_message = ""
for color in colors:
    r,g,b = [1 if x>0 else 0 for x in color]
    bits = str(r) + str(g) + str(b)
    dec_message += bits
char = [dec_message[i:i+8] for i in
    range(0,len(dec_message),8)]
final = ''.join(chr(int(c,2)) for c in char)
print(final)