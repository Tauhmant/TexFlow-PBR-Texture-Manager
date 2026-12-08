from pathlib import Path

SUPPORTED_EXTENSIONS = [".png", ".jpg", ".jpeg", ".tga", ".tif", ".tiff", ".exr", ".bmp"]

# Find supported texture files in a folder
def scan_folder(folder_path):
    textures = []

    for file in Path(folder_path).rglob("*"):
        if file.is_file() and file.suffix.lower() in SUPPORTED_EXTENSIONS:
            textures.append(file)

    return textures

def main():
    print("Welcome to TexFlow!")

    folder_path = input("Enter texture folder path: ")

    # Check if the folder exists
    if not Path(folder_path).is_dir():
        print("Invalid folder path.")
        return

    textures = scan_folder(folder_path)

    # Display found textures
    print(f"\nFound {len(textures)} textures:")

    for texture in textures:
        print(texture.name)

if __name__ == "__main__":
    main()