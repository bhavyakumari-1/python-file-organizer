import os
import shutil

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt"],
    "Spreadsheets": [".xls", ".xlsx", ".csv"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Audio": [".mp3", ".wav", ".aac"],
    "Code": [".py", ".html", ".css", ".js", ".cpp", ".c"],
    "Archives": [".zip", ".rar", ".7z"],
}


def get_category(file_extension):
    for category, extensions in FILE_TYPES.items():
        if file_extension.lower() in extensions:
            return category

    return "Others"


def organize_folder(folder_path):
    if not os.path.exists(folder_path):
        print("Folder does not exist. Please enter a valid path.")
        return

    if not os.path.isdir(folder_path):
        print("The path you entered is not a folder.")
        return

    moved_files = 0

    for filename in os.listdir(folder_path):
        full_file_path = os.path.join(folder_path, filename)

        if os.path.isdir(full_file_path):
            continue

        name, extension = os.path.splitext(filename)
        category = get_category(extension) if extension else "Others"

        category_folder = os.path.join(folder_path, category)
        os.makedirs(category_folder, exist_ok=True)

        destination_path = os.path.join(category_folder, filename)

        if os.path.exists(destination_path):
            counter = 1
            while os.path.exists(destination_path):
                new_filename = f"{name}_{counter}{extension}"
                destination_path = os.path.join(category_folder, new_filename)
                counter += 1

        shutil.move(full_file_path, destination_path)
        moved_files += 1
        print(f"Moved: {filename} -> {category}/")

    print(f"\nOrganization complete. Total files moved: {moved_files}")


if __name__ == "__main__":
    print("Python File Organizer")
    print("---------------------")
    folder = input("Enter the folder path you want to organize: ").strip().strip('"')
    organize_folder(folder)