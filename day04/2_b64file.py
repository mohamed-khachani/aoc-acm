from pathlib import Path
from PIL import Image

binary = Path("./expediente-10/lista-de-quejas.txt").read_text().strip()

# Probamos a convertir el binario a texto.
decoded = "".join(
    chr(int(binary[i:i + 8], 2))
    for i in range(0, len(binary), 8)
)

Path("decoded.txt").write_text(decoded)

# No obtenemos texto legible.
# Comparamos la longitud del binario con las imágenes.

print("Bits:", len(binary))

for file in Path(".").glob("*.png"):
    img = Image.open(file)
    w, h = img.size

    print(f"{file.name}: {w} x {h} = {w * h}")

    if w * h == len(binary):
        print("Coincide con la longitud del binario")

# nada en el decoded