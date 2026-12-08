from pathlib import Path
import re

SUPPORTED_EXTENSIONS = [".png", ".jpg", ".jpeg", ".tga", ".tif", ".tiff", ".exr", ".bmp"]

TEXTURE_TYPES = {
    "BaseColor": r"base[_ -]?color|albdeo|diffuse|diff|color|col",
    "Normal": r"normal[_ -]?(gl|dx)?|nrm|nor",
    "Roughness": r"roughness|rough",
    "Metallic": r"metallic|metalness|metal",
    "AO": r"ambient[_ -]?occlusion|occlusion|ao",
    "Height": r"height|displacement|disp",
    "Opacity": r"opacity|alpha|mask",
    "Emissive": r"emissive|emission",
    "Specular": r"specular|spec",
    "Glossiness": r"glossiness|gloss"
}

# Find supported texture files in a folder
def scan_folder(folder_path):
    textures = []

    for file in Path(folder_path).rglob("*"):
        if file.is_file() and file.suffix.lower() in SUPPORTED_EXTENSIONS:
            textures.append(file)

    return textures

def recognize_texture(file):
    filename = file.stem.lower()

    for texture_type, pattern in TEXTURE_TYPES.items():
        if re.search(rf"(?<![a-z0-9])(?:{pattern})(?![a-z0-9])", filename):
            return texture_type

    return "Unknown"    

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
        texture_type = recognize_texture(texture)
        print(f"{texture.name} -> {texture_type}")

if __name__ == "__main__":
    main()