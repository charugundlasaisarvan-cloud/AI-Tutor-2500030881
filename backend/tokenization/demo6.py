# word level tokenization
text = input("Enter a sentence: ") or "I love programming in Python"
print("Original text:", text)
tokens = text.split()
print("Tokens:", tokens)
print("Number of tokens:", len(tokens))
