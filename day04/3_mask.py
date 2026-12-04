from pathlib import Path
from PIL import Image

binary = Path("./expediente-10/lista-de-quejas.txt").read_text().strip()

j = 0
for file in Path("./expediente-10").glob("*.png"):
    j += 1
    if file.name.startswith("mask-"):
        continue

    img = Image.open(file).convert("RGB")
    pixels = list(img.getdata())

    if len(pixels) != len(binary):
        continue

    # ocultar los píxeles correspondientes a los unos
    for i in range(len(binary)):
        if binary[i] == "1":
            pixels[i] = (255, 255, 255)

    img.putdata(pixels)
    img.save(f"3_mask-{j}.png")
