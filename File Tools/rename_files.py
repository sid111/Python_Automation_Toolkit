
import os

folder = input("Enter folder path: ")
prefix = input("Enter filename prefix: ")

for count, filename in enumerate(os.listdir(folder), start=1):
    old_path = os.path.join(folder, filename)
    if os.path.isfile(old_path):
        ext = os.path.splitext(filename)[1]
        new_name = f"{prefix}_{count}{ext}"
        os.rename(old_path, os.path.join(folder, new_name))

print("Files renamed successfully.")
