import time
import random

# Sentences for typing
sentences = [
    "Data science is the future of technology.",
    "Python is a versatile programming language.",
    "Machine learning requires clean data.",
    "Practice makes a man perfect.",
    "Typing speed test helps improve accuracy."
]

# Pick a random sentence
sentence = random.choice(sentences)
print("\nType this sentence:\n")
print(sentence)

input("\nPress Enter when you are ready...")

# Start timer
start_time = time.time()

# User types
typed = input("\nStart typing here:\n")

# End timer
end_time = time.time()

# Calculate results
time_taken = round(end_time - start_time, 2)
words = len(typed.split())
wpm = round((words / (time_taken / 60)), 2)

# Accuracy
original_words = sentence.split()
typed_words = typed.split()
correct = 0
for i in range(min(len(original_words), len(typed_words))):
    if original_words[i] == typed_words[i]:
        correct += 1

accuracy = round((correct / len(original_words)) * 100, 2)

# Show result
print(f"\nTime taken: {time_taken} seconds")
print(f"Your typing speed: {wpm} words per minute (WPM)")
print(f"Accuracy: {accuracy}%")