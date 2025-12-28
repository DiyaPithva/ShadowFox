import os
from PIL import Image

def remove_corrupted_images(folder_path):
    removed = 0
    for root, _, files in os.walk(folder_path):
        for file in files:
            file_path = os.path.join(root, file)
            try:
                img = Image.open(file_path)
                img.verify()
            except Exception:
                print(f"❌ Removing corrupted image: {file_path}")
                os.remove(file_path)
                removed += 1
    print(f"✅ Done! Removed {removed} corrupted images from {folder_path}")

# Paths to clean
paths = [
    "dataset/train/cats",
    "dataset/train/dogs",
    "dataset/validation/cats",
    "dataset/validation/dogs"
]

for path in paths:
    remove_corrupted_images(path)
