'''
3.Write to a File
    Write a program to create a text file and write some content to it.
    Using file functions like write and open.
'''

f = open("sample.txt", "w")
f.write("This is a sample text file.\n")
f.write("It contains multiple lines of text.\n")
f.close()

f = open("sample.txt", "r")
content = f.read()
print(content)
f.close()

f = open("sample.txt", "a")
f.write("This line is appended to the file.\n")
f.close()

f = open("sample.txt", "r")
content = f.read()
print(content)
f.close()

