import os
import shutil
import zipfile

from datetime import datetime

def backup_folder(source_folder: str, backup_root: str) -> str:
    if not os.path.exists(source_folder):
        raise FileNotFoundError(f"Source folder not found: {source_folder}")

    os.makedirs(backup_root, exist_ok=True)

    folder_name = os.path.basename(os.path.normpath(source_folder))
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    backup_path = os.path.join(backup_root, f"{folder_name}_{timestamp}")

    shutil.copytree(source_folder, backup_path)
    return backup_path

def zip_backup(source_folder: str, backup_root: str) -> str:
    if not os.path.exists(source_folder):
        raise FileNotFoundError(f"Source folder not found: {source_folder}")

    os.makedirs(backup_root, exist_ok=True)

    folder_name = os.path.basename(os.path.normpath(source_folder))
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    zip_path = os.path.join(backup_root, f"{folder_name}_{timestamp}.zip")

    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for root, _, files in os.walk(source_folder):
            for file in files:
                full_path = os.path.join(root, file)
                rel_path = os.path.relpath(full_path, source_folder)
                z.write(full_path, arcname=rel_path)

    return zip_path

def main():
    source = input("Enter the folder to back up: ").strip()
    destination = input("Enter the backup destination folder: ").strip()
    option = input("Do you want to save the backup as a folder or a zip?(folder or zip): ")

    if option == "folder":
        # Call the backup_folder function
        try:
            backup_path = backup_folder(source, destination)
            print(f"Backup complete: {backup_path}")
        except Exception as e:
            print(f"Backup failed: {e}")
        
    elif option == "zip":
        # Call the zip_backup function
        try:
            zip_path = zip_backup(source, destination)
            print(f"Zip backup complete: {zip_path}")
        except Exception as e:
            print(f"Zip backup failed: {e}")

    else:
        pass

    

if __name__ == "__main__":
    main()
