# ==========================================
# PYTHON STRINGS - PART 2
# ==========================================

# ------------------------------------------
# 1. strip(), lstrip(), rstrip()
# ------------------------------------------
text = "   Python Programming   "

print(text.strip())      # Remove spaces from both sides
print(text.lstrip())     # Remove spaces from left
print(text.rstrip())     # Remove spaces from right


# ------------------------------------------
# 2. replace()
# ------------------------------------------
text = "I like Java"

print(text.replace("Java", "Python"))


# ------------------------------------------
# 3. split()
# ------------------------------------------
text = "Python,Java,C++,AI"

print(text.split(","))

sentence = "Machine Learning is Awesome"
print(sentence.split())


# ------------------------------------------
# 4. join()
# ------------------------------------------
languages = ["Python", "Java", "C++"]

print(" ".join(languages))
print("-".join(languages))
print(",".join(languages))


# ------------------------------------------
# 5. find()
# ------------------------------------------
text = "Machine Learning"

print(text.find("Learning"))
print(text.find("AI"))


# ------------------------------------------
# 6. index()
# ------------------------------------------
text = "Machine Learning"

print(text.index("Learning"))

# index() gives error if not found
# print(text.index("AI"))


# ------------------------------------------
# 7. count()
# ------------------------------------------
text = "banana"

print(text.count("a"))
print(text.count("na"))


# ------------------------------------------
# 8. startswith() and endswith()
# ------------------------------------------
text = "Python Programming"

print(text.startswith("Python"))
print(text.endswith("Programming"))
print(text.endswith("Java"))


# ------------------------------------------
# 9. isalpha()
# ------------------------------------------
print("Python".isalpha())
print("Python123".isalpha())


# ------------------------------------------
# 10. isdigit()
# ------------------------------------------
print("12345".isdigit())
print("123a".isdigit())


# ------------------------------------------
# 11. isalnum()
# ------------------------------------------
print("Python123".isalnum())
print("Python 123".isalnum())


# ------------------------------------------
# 12. islower() and isupper()
# ------------------------------------------
print("python".islower())
print("PYTHON".isupper())
print("Python".islower())


# ------------------------------------------
# 13. isspace()
# ------------------------------------------
print("     ".isspace())
print(" Python ".isspace())


# ------------------------------------------
# 14. center(), ljust(), rjust()
# ------------------------------------------
text = "Python"

print(text.center(20, "-"))
print(text.ljust(20, "-"))
print(text.rjust(20, "-"))


# ------------------------------------------
# 15. zfill()
# ------------------------------------------
number = "45"

print(number.zfill(5))


# ------------------------------------------
# 16. casefold()
# ------------------------------------------
text = "PYTHON"

print(text.casefold())


# ------------------------------------------
# 17. partition()
# ------------------------------------------
text = "Python is Awesome"

print(text.partition("is"))


# ------------------------------------------
# 18. encode()
# ------------------------------------------
text = "Python"

print(text.encode())


# ------------------------------------------
# 19. String Formatting using format()
# ------------------------------------------
name = "Shrikant"
age = 20

print("My name is {} and I am {} years old.".format(name, age))

print("My name is {0} and I am {1} years old.".format(name, age))

print("My name is {n} and I am {a} years old.".format(n=name, a=age))


# ------------------------------------------
# 20. f-Strings (Recommended)
# ------------------------------------------
name = "Shrikant"
marks = 92

print(f"My name is {name}.")
print(f"My marks are {marks}.")
print(f"Next Year Marks = {marks + 5}")


# ------------------------------------------
# 21. Escape Characters
# ------------------------------------------
print("Hello\nWorld")

print("Hello\tWorld")

print("Python\\Programming")

print("He said \"Hello\"")

print('It\'s Python')


# ------------------------------------------
# 22. Raw Strings
# ------------------------------------------
path = r"C:\Users\Shrikant\Documents"

print(path)


# ------------------------------------------
# 23. String Comparison
# ------------------------------------------
print("apple" == "apple")
print("apple" == "Apple")
print("apple" > "Apple")
print("banana" > "apple")


# ------------------------------------------
# 24. Loop Through a String
# ------------------------------------------
text = "Python"

for ch in text:
    print(ch)


# ------------------------------------------
# 25. Reverse String
# ------------------------------------------
text = "Machine"

print(text[::-1])


# ------------------------------------------
# 26. Palindrome Check
# ------------------------------------------
word = "madam"

if word == word[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")


# ------------------------------------------
# 27. Count Vowels
# ------------------------------------------
text = "Machine Learning"

count = 0

for ch in text.lower():
    if ch in "aeiou":
        count += 1

print("Total Vowels:", count)


# ------------------------------------------
# 28. Remove Spaces
# ------------------------------------------
text = "Machine Learning"

print(text.replace(" ", ""))


# ------------------------------------------
# 29. Reverse Words
# ------------------------------------------
text = "Python is Awesome"

words = text.split()

print(words[::-1])


# ------------------------------------------
# 30. String Immutability
# ------------------------------------------
text = "Python"

# text[0] = "J"   # Error

text = "J" + text[1:]

print(text)