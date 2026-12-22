# Files

f = open('text.txt', 'r')
size_to_read = 1000
contents = f.read(size_to_read)
while len(contents) > 0:
    print(contents)
    contents = f.read(size_to_read)

f.close()

fi = open('text.txt', 'w+')
fi.write("Who is Gojo Satarou?")
summa = "Who is Gojo Satarou?"
fi.seek(len(summa))
fi.write(" I am the houroured one!")
fi.close()
