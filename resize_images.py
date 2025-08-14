import os
from PIL import Image

# Settings
input_folder = "input_images"
output_folder = "output_images"
max_size = (800, 600)  # Max width, height

os.makedirs(output_folder, exist_ok=True)

for file in os.listdir(inpu_timages):
    if file.lower().endswith((".jpg", ".jpeg", ".png")):
        path = os.path.join(input_images, file)
        img = Image.open(path)
        img.thumbnail(max_size)  # Keep aspect ratio
        img.save(os.path.join(output_images, file))
        print(f"Resized: {file}")

print(" Done!")