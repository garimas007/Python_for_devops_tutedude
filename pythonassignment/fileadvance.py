'''
4. Read from a File 
    We used open in read mode and file.read to read and print to display. 
'''
file = open("sample.txt", "r")
content = file.read()
print(content)
file.close()
