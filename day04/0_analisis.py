from pathlib import Path
from collections import Counter
from PIL import Image
import base64

for file in sorted(Path("./expediente-10").iterdir()):
    if not file.is_file() or file.suffix == ".py":
        continue

    print(f"\n--- {file.name} ---")
    print(f"Tamaño: {file.stat().st_size} bytes")

    if file.suffix == ".txt":
        content = file.read_text().strip()

        if "misión" in file.stem.lower():
            print("Es el enunciado del ejercicio")

        elif set(content) <= {"0", "1"}:
            print("El archivo contiene datos binarios")
            print(f"Longitud: {len(content)}")
            print(Counter(content))

        else:
            print(f"Contenido: {content[:500]}")

            try:
                base64.b64decode(content, validate=True)
                print("Posible codificación Base64")
            except ValueError:
                pass

    elif file.suffix == ".png":
        with Image.open(file) as img:
            print(f"Dimensiones: {img.width} x {img.height}")
            print(f"Número de píxeles: {img.width * img.height}")
            print(f"Modo: {img.mode}")
            print(f"Metadatos: {img.info}")

# png tiene mismo numero de pixeles que longitud de lista-de-quejas.txt
