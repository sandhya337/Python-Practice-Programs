text = input("Enter a word: ")

reverse_text = text[::-1]

if text == reverse_text:
    print(text, "is a Palindrome")
else:
    print(text, "is not a Palindrome")