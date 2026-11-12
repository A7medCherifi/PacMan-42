from PIL import Image

with Image.open("assets/maze/Heart1.png") as img:

    resized_img = img.resize((80, 80))
    resized_img.save("assets/maze/Heart01.png")
with Image.open("assets/maze/Heart_death.png") as img:

    resized_img = img.resize((80, 80))
    resized_img.save("assets/maze/HeartDeath.png")