from pathlib import Path

root_dir = Path('./Files')

for files in root_dir.iterdir():
    new_Filename = "new-" + files.stem
    print(new_Filename)
    new_Pathname = files.with_name(new_Filename)
    print(new_Pathname)
    files.rename(new_Pathname)