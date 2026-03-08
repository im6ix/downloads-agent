from langchain.tools import tool
from config import CATEGORY_DIRS,DUPLICATES_DIR
from pathlib import Path
import shutil

@tool
def move_file(filepath:str, category:str):
    """use this tool to move files from one directory to another"""
    
    destination = CATEGORY_DIRS.get(category, Path.home() / "Downloads" / "_organized" / "Misc")
    destination.mkdir(parents = True, exist_ok = True)

    destination_path = destination / Path(filepath).name
    counter = 1
    while destination_path.exists():
        new_name = f"{Path(filepath).stem}_{counter}{Path(filepath).suffix}"
        destination_path = destination / new_name
        counter += 1

    shutil.move(filepath, destination_path)
    print(f"[TOOL: move] {filepath} -> {destination}")
    return f"moved file sucessfully to {destination}"


@tool
def move_duplicate(filepath: str):
    """use this tool to move duplicates files"""

    destination = DUPLICATES_DIR
    destination.mkdir(parents = True, exist_ok = True)

    destination_path = destination / Path(filepath).name
    counter = 1
    while destination_path.exists():
        new_name = f"{Path(filepath).stem}_{counter}{Path(filepath).suffix}"
        destination_path = destination / new_name
        counter += 1

    shutil.move(filepath, destination_path)
    print(f"[TOOL: move_duplicate] {filepath} -> {destination}")
    return f"moved duplicate sucessfully to {destination}"