from pathlib import Path

p1 = Path('Files/file2.txt')

print(type(p1), p1)

if not p1.exists():
    with open(p1, 'w') as file:
        file.write("Content 3")
        
print(p1.name)
print(p1.stem)
print(p1.suffix)

p2 = Path('Files')
print(p2.iterdir())

for item in p2.iterdir():
    print(item)
