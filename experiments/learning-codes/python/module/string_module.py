import string

# Lowercase English letters
print(string.ascii_lowercase)

# Uppercase English letters
print(string.ascii_uppercase)

# All English letters (uppercase + lowercase)
print(string.ascii_letters)

# Decimal digits (0-9)
print(string.digits)

# Hexadecimal digits (0-9, a-f, A-F)
print(string.hexdigits)

# Octal digits (0-7)
print(string.octdigits)

# Punctuation characters
print(string.punctuation)

# Whitespace characters
print(repr(string.whitespace))

# All printable characters
print(string.printable)


# Check whether a character belongs to a particular collection
print("A" in string.ascii_uppercase)
print("5" in string.digits)
print("@" in string.punctuation)


# capwords(): Capitalize the first letter of each word
text = "hello python programming"
print(string.capwords(text))


# Template: Create a string with placeholders
template = string.Template("Hello, $name!")

# Substitute placeholder values
print(template.substitute(name="John"))

# Substitute without raising an error for missing placeholders
print(template.safe_substitute(name="Alice"))


# String constants in practical examples

# Generate a string containing only letters
letters = string.ascii_letters
print(letters)

# Generate a string containing only digits
numbers = string.digits
print(numbers)

# Combine letters and digits
characters = string.ascii_letters + string.digits
print(characters)
