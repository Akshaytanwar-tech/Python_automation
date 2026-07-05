from pathlib import Path

p1 = Path('Files/file3.txt')

print(p1)

if not p1.exists():
    with open(p1, 'w') as file:
        file.write("This file is made for practise purpose to create a file and write inside it. Now i am changing the file let see what will happen")
        
with open(p1, "w") as file3:
    file3.write("Now this is new file")
        
with open(p1, "r") as file3:
    print(file3.read())
