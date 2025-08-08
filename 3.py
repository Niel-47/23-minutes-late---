flash = []
print("Welcome to The Flashcard Application!")

while (True):
    word = input("Enter a word to add to the flashcard (or type 'exit' to finish): ")
    meaning = input("Enter the meaning of the word: ")

    flash.append(flashcard(word, meaning))
    option = int(input("Do you want to add another flashcard? (1 for Yes, 0 for No): "))

    if (option):
        break

print("\nYour Flashcards")
for i in flash:
    print(">", i)


class flashcard:
    def __init__(self, word, meaning):
      self.word = word
      self.meaning = meaning
    def __str__(self):
      return self.word+'('+self.meaning+')'

flash = []
print("Welcome to The Flashcard Application!")

while (True):
    word = input("Enter a word to add to the flashcard (or type 'exit' to finish): ")
    meaning = input("Enter the meaning of the word: ")

    flash.append(flashcard(word, meaning))
    option = int(input("Do you want to add another flashcard? (1 for Yes, 0 for No): "))

    if (option):
        break