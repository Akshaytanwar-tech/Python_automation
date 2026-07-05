from pathlib import Path

root_path = Path('./Files')

file_paths = root_path.glob("**/*")

for path in file_paths:
    print(path.parts[-2])