# Text Statistics Tool

sentence = input("Enter a sentence: ")         #firt input

total_chars = len(sentence)          #finds all chars inc. spaces
words = sentence.split()
total_words = len(words)

vowels = 0
consonants = 0

for ch in sentence.lower():
    if ch.isalpha():
        if ch in "aeiou":
            vowels += 1
        else:
            consonants += 1

# counts non-space characters
non_space_chars = 0
for ch in sentence:
    if ch != " ":
        non_space_chars += 1

avg_word_len = non_space_chars / total_words

# find longest word
longest_word = ""
for w in words:
    if len(w) > len(longest_word):
        longest_word = w

print("Total characters:", total_chars)
print("Total words:", total_words)
print("Vowels:", vowels)
print("Consonants:", consonants)
print(f"Average word length: {avg_word_len:.2f}")
print("Longest word:", longest_word)