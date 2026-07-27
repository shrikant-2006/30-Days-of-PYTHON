#What is Strings?
name = "Shrikant"
city = 'Karnal'
country = """India"""

print(name)
print(city)
print(country)

#Type of a String
name = "Python"

print(type(name))

#Creating Strings
a = "Hello"

b = 'World'

c = """Welcome to Python"""

print(a)
print(b)
print(c)

#Accessing Characters (Indexing)
text = "Machine"

print(text[0])
print(text[1])
print(text[2])
print(text[6])

#Negative Indexing
text = "Machine"

print(text[-1])
print(text[-2])
print(text[-3])

#String Length
language = "Python"

print(len(language))

#String Slicing
text = "MachineLearning"

print(text[0:7])

print(text[7:15])

print(text[:7])

print(text[7:])

print(text[:])

#Step Slicing
text = "MachineLearning"

print(text[::2])

print(text[::3])

print(text[::-1])

#String Concatenation
first = "Machine"

second = "Learning"

print(first + second)

print(first + " " + second)

#String Repetition
word = "AI "

print(word * 5)

#Membership Operators
text = "Python Programming"

print("Python" in text)

print("Java" in text)

print("Java" not in text)

#String Methods
text = "python"

print(text.upper())

text = "PYTHON"

print(text.lower())

text = "machine learning"

print(text.title())

text = "python"

print(text.capitalize())

text = "Python"

print(text.swapcase())

