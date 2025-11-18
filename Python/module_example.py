import datetime

currenttime = datetime.datetime.now()
print("Current date and time:")
print(currenttime.strftime("%Y-%m-%d %H:%M:%S"))

# example of module in python

print("Enter your name:")
name = input()

def greet(name):
    return f"Hello, {name}!"

# --- IGNORE ---
def farewell(name):
    return f"Goodbye, {name}!"

def add(a, b):
    return a + b

if __name__ == "__main__":
    print(greet(name)) 
    print(farewell(name))
    print("2 + 3 =", add(2, 3))

