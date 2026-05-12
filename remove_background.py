from PIL import Image
import os

img_path = 'assets/images/website-logo.jpg'
out_path = 'assets/images/website-logo.png'

if not os.path.exists(img_path):
    print(f"Error: {img_path} not found")
    exit(1)

img = Image.open(img_path).convert("RGBA")
datas = img.getdata()

newData = []
for item in datas:
    # item: (R, G, B, A)
    # If pixel is "white" (threshold 240+ in each channel), make it transparent
    if item[0] > 240 and item[1] > 240 and item[2] > 240:
        newData.append((255, 255, 255, 0))
    else:
        newData.append(item)

img.putdata(newData)
img.save(out_path, "PNG")
print(f"Saved transparent logo to {out_path}")
