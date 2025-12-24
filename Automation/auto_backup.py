import shutil
import datetime

source = input("Source folder path: ")
destination = input("Backup destination path: ")

date = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
backup_path = f"{destination}/backup_{date}"

shutil.copytree(source, backup_path)
print("Backup completed successfully.")
