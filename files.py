# Files

f = open('text.txt', 'r')
contents = f.read()
print(contents)
f.close()

with open('text.txt', 'w+') as f:  
    f.write("Who's the hero?")
    print(f.name)
    print(f.mode)

print(f.closed)

with open ('text.txt', 'r') as fi:
    for line in fi:
        print(line, end=' ')  