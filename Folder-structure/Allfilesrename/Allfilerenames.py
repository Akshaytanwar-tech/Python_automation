from pathlib import Path

root_path = Path('./Folder-structure/Allfilesrename/Files') #reaching to the path
path_dir = root_path.glob("**/*") # it will the whole path

for path in path_dir: #
    new_path =  "new-" + path.parts[-1] # it will make a new file name like new-file1
    new_path_formate = path.with_name(new_path) # it will create whole path with that file name
    path.rename(new_path_formate) # it will rename the file 
    
