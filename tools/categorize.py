from pathlib import Path
from langchain.tools import tool
from config import CATEGORIES

@tool
def categorize(filename : str):
    """use this too when there is a file that we want to know what category it belongs to"""
    print(f"[TOOL: categorize] {filename}")
    extension = Path(filename).suffix
    for key, values in CATEGORIES.items():
        if extension in values:
            return key
        
    return "Misc"