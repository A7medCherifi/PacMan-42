from PIL import Image

img = Image.open("assets/hud/hud_text/small/dot.png")
resized_img = img.resize((4, 25))
resized_img.save("assets/hud/hud_text/small/dot.png")