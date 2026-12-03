sentence = input("Enter a sentence: ")

print("Length of the string =", len(sentence))
print("Uppercase =", sentence.upper())
print("Lowercase =", sentence.lower())

clean = sentence.strip()
print("After removing leading and trailing spaces =", clean)

old_word = input("Enter the word to replace: ")
new_word = input("Enter the new word: ")
print("After replacing =", clean.replace(old_word, new_word))

ch = input("Enter a character to count: ")
print("Occurrences of", ch, "=", clean.count(ch))

start = input("Enter a substring to check at the start: ")
print("Starts with", start, "?", clean.startswith(start))

end = input("Enter a substring to check at the end: ")
print("Ends with", end, "?", clean.endswith(end))

second = input("Enter another string: ")
print("Concatenation =", clean + " " + second)
print("Repetition =", second * 3)
print("Is the second string in the sentence?", second in clean)
print("Is the second string not in the sentence?", second not in clean)
