import hashlib
from pathlib import Path
from langchain.tools import tool
from config import CATEGORY_DIRS

def compute_file_hash(file_path, algorithm='sha256'):
    hash_func = hashlib.new(algorithm)
    with open(file_path, 'rb') as file:
        while chunk := file.read(8192):
            hash_func.update(chunk)
    return hash_func.hexdigest()

@tool
def checking_dupe(filepath: str) -> bool:
    """Check if a duplicate of this file already exists in any organized folder."""
    print(f"[TOOL: dedupe] {filepath}")
    incoming_hash = compute_file_hash(filepath)
    for destination in CATEGORY_DIRS.values():
        if destination.exists():
            for existing_file in destination.rglob("*"):
                if existing_file.is_file():
                    if compute_file_hash(existing_file) == incoming_hash:
                        return True
    return False