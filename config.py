from pathlib import Path

DOWNLOADS_DIR = Path.home() / "Downloads"
DUPLICATES_DIR = Path.home() / "Duplicates" # added this to point at a folder for the dupes

CATEGORY_DIRS = {
    "Pictures": Path.home() / "Pictures",
    "Videos": Path.home() / "Videos",
    "Music": Path.home() / "Music",
    "Documents": Path.home() / "Documents",
    "Code": Path.home() / "Downloads" / "_organized" / "Code",
    "Archives": Path.home() / "Downloads" / "_organized" / "Archives",
    "Executables": Path.home() / "Downloads" / "_organized" / "Executables",
}

CATEGORIES = {
    "Pictures": [".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Music": [".mp3", ".wav", ".flac", ".m4a"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx"],
    "Code": [".py", ".js", ".ts", ".html", ".css", ".json", ".yaml", ".yml"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Executables": [".exe", ".msi", ".bat"],
}