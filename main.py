import os
import shutil

# Organize files by putting files with the same extension in one folder
path = input("Enter Path: ")
files = os.listdir(path)

for file in files:
    full_path = os.path.join(path, file)

    if not os.path.isfile(full_path):
        continue

    filename, extension = os.path.splitext(file)
    extension = extension[1:] 

    # Group files with no extension into a dedicated folder
    if not extension:
        extension = "no_extension"

    dest_dir = os.path.join(path, extension)

    if not os.path.exists(dest_dir):
        os.makedirs(dest_dir)

    shutil.move(full_path, os.path.join(dest_dir, file))
