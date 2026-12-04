from pathlib import Path
from Crypto.Cipher import ARC4
import base64

# Clave obtenida al juntar las imágenes.
key = b"lidialllaoel"

text = Path("./expediente-10/recados-del-martes.txt").read_text().strip()

# Descodificamos el Base64 y aplicamos RC4.
data = base64.b64decode(text)
cipher = ARC4.new(key)
decoded = cipher.decrypt(data).decode("utf-8")

print(decoded)

Path("5_decoded.txt").write_text(decoded)