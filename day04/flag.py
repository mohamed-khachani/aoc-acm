from pathlib import Path

text = Path("./expediente-10/recados-del-martes.txt").read_text().strip()

# El mensaje descifrado indica que debemos extraer
# los caracteres del 58 al 66 del texto cifrado original.
flag = text[57:66]

print("Flag:", flag)

Path("6_flag.txt").write_text(flag)