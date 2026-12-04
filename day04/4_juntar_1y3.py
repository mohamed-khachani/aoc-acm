from PIL import Image, ImageChops

img1 = Image.open("3_mask-1.png").convert("RGB")
img3 = Image.open("3_mask-3.png").convert("RGB")

# Superponemos las imágenes conservando los píxeles más oscuros.
result = ImageChops.darker(img1, img3)

result.save("4_combined.png")
result.show()

# Al juntar las imágenes podemos leer la clave completa.