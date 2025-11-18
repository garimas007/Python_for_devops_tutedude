print("Hi enter your age:")
age = int(input()) 
print("Your age is:" , age  , "years")

if age < 18:
    print("You are a minor.")
else:
    print("You are an adult.")


# if you have more than one condition to check you can use elif

print("Enter your score:")
score = int(input())
print("Your score is:", score)
if score >= 90:
    print("You got an A.")
elif score >= 80:
    print("You got a B.")
elif score >= 70:
    print("You got a C.")
elif score >= 60:
    print("You got a D.")
else:
    print("You got an F.")

