# TexFlow - PBR Texture Manager

## Repository
https://github.com/Tauhmant/TexFlow-PBR-Texture-Manager

## Demo
https://youtu.be/GBuyp6bHESA

## Description
TexFlow is a Python desktop app that help 3D artists aitomatically indentify, rename, and organize texture files. All your texture files in one simple library which simplifies texture management, especially when working with software like Maya 3D, Blender and Unreal Engine.
As a 3D artist myself, I wanted to create something meaningful and a tool that I can actually use and it could simplify this process.

## Features
- Folder Scanner
	- Allows user to scan a specific folder for supported texture files
- Texture Recognition
	- Identify comming PBR textures
- Material Grouping
	- Groups related textures into folders based on their material names and texture types
- Automatic Renaming
	- Generates consistent filenames while preserving the original file extensions
- Automatic Ogranization
	- Copies textures into separate material folder
- UDIM Support
	- Recognizes UDIM tile numbers, groups tiles belonging to the same texture set, and preserves their numbers during renaming
- Missing Texture Detection
	- Shows which common texture maps are missing from a material's texture set
- Duplicate Handling
	- Prevents existing files from being overwritten by generating unique filenames

## Project Structure
 - src/project.py - Contains main program and all functions
 - requirements.txt - project dependencies
 - proposal.md - original project plan and idea
 - README.md - documentation

## How to requirements
Python 3.10 or newer is recommended

Run the following command from the root of the repository:
python src/project.py