from pathlib import Path
import re
import shutil

SUPPORTED_EXTENSIONS = [".png", ".jpg", ".jpeg", ".tga", ".tif", ".tiff", ".exr", ".bmp"]

TEXTURE_TYPES = {
    "BaseColor": r"base[_ -]?color|albedo|diffuse|diff|color|col",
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

REQUIRED_TEXTURES = ["BaseColor", "Normal", "Roughness", "Metallic"]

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

def get_udim(file):
    match = re.search(r"\.(1\d{3}$)", file.stem)

    if match and int(match.group(1)) >= 1001:
        return match.group(1)

    return None

def get_material_name(file):
    filename = file.stem.lower()
    udim = get_udim(file)
    if udim:
        filename = filename.removesuffix(f".{udim}")
    texture_type = recognize_texture(file)

    if texture_type != "Unknown":
        pattern = TEXTURE_TYPES[texture_type]
        filename = re.sub(rf"(?<![a-z0-9])(?:{pattern})(?![a-z0-9])", "", filename)

    filename = re.sub(r"(?<![a-z0-9])\d+k(?![a-z0-9])", "", filename)

    filename = re.sub(r"[_\s-]+", "_", filename)
    filename = filename.strip("_")

    return filename or "unnamed"

def group_textures(textures):
    materials = {}

    for texture in textures:
        material_name = get_material_name(texture)
        texture_type = recognize_texture(texture)

        if material_name not in materials:
            materials[material_name] = []

        materials[material_name].append({
            "file": texture,
            "type": texture_type
        })

    return materials

def generate_filename(file, material_name, texture_type):
    if texture_type == "Unknown":
        return file.name

    extension = file.suffix.lower()
    udim = get_udim(file)

    if udim:
        return f"{material_name}_{texture_type}.{udim}{extension}"

    return f"{material_name}_{texture_type}{extension}"

def get_unique_path(destination):
    counter = 1
    unique_path = destination
    udim = get_udim(destination)

    while unique_path.exists():
        if udim:
            name = destination.stem.removesuffix(f".{udim}")
            new_name = f"{name}_{counter}.{udim}{destination.suffix}"
        else:
            new_name = f"{destination.stem}_{counter}{destination.suffix}"

        unique_path = destination.with_name(new_name)
        counter+=1

    return unique_path

def organize_textures(materials, output_folder):
    output_path = Path(output_folder)
    copied_count = 0

    for material_name, texture_list in materials.items():
        material_folder = output_path / material_name
        material_folder.mkdir(parents=True, exist_ok=True)

        for texture in texture_list:
            source = texture["file"]

            new_name = generate_filename(source, material_name, texture["type"])

            destination = material_folder / new_name
            destination = get_unique_path(destination)

            shutil.copy2(source, destination)
            copied_count += 1

    return copied_count

def detect_missing_textures(texture_list):
    availiable_types = []

    for texture in texture_list:
        availiable_types.append(texture["type"])

    missing = []

    for texture_type in REQUIRED_TEXTURES:
        if texture_type not in availiable_types:
            missing.append(texture_type)

    return missing

def check_udim_tiles(texture_list):
    tiles = {}
    
    for texture in texture_list:
        udim = get_udim(texture["file"])

        if not udim:
            continue

        if udim not in tiles:
            tiles[udim] = []

        tiles[udim].append(texture)

    missing_tiles = {}

    for udim, textures in sorted(tiles.items()):
        missing = detect_missing_textures(textures)

        if missing:
            missing_tiles[udim] = missing

    return missing_tiles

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

    materials = group_textures(textures)

    print(f"Found {len(materials)} materials:")

    for material_name, texture_list in materials.items():
        print(f"\nMaterials: {material_name}")

        missing = detect_missing_textures(texture_list)

        if missing:
            print(f"    Missing: {', '.join(missing)}")
        else:
            print("     All expected textures found.")

        missing_tiles = check_udim_tiles(texture_list)

        for udim, missing_maps in missing_tiles.items():
            print(f"    UDIM {udim} missing: {', '.join(missing_maps)}")

        for texture in texture_list:
            new_name = generate_filename(
                texture["file"],
                material_name,
                texture["type"]
            )

            print(f"    {texture['file'].name} -> {new_name}")

    choice = input("\nOrganize textures? (y/n): ")

    if choice.lower() == "y":
        output_folder = input("Enter output folder path: ")

        if not output_folder.strip():
            print("Invalid output folder.")
            return

        source_path = Path(folder_path).resolve()
        output_path = Path(output_folder).resolve()

        if output_path.is_relative_to(source_path):
            print("Choose an output folder outisde the source folder.")
            return

        copied = organize_textures(materials, output_folder)

        print(f"\nSuccessfully copied {copied} textures!")
        print(f"Output folder: {output_folder}")
    else:
        print("Organization cancelled.")

if __name__ == "__main__":
    main()