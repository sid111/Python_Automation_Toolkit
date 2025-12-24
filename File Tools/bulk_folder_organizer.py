import os
import shutil

folder = input("Enter folder path: ")

for file in os.listdir(folder):
    file_path = os.path.join(folder, file)
    if os.path.isfile(file_path):
        ext = file.split('.')[-1]
        target_dir = os.path.join(folder, ext)

        os.makedirs(target_dir, exist_ok=True)
        shutil.move(file_path, os.path.join(target_dir, file))

print("Files organized by extension.")
