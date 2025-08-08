import random

class FruitQuiz:
    def __init__(self):
        self.fruits = {'apple':'A sweet red fruit;','banana':'A long yellow fruit;', 'orange':'A round orange fruit;' ,'Watermelon':' A large green fruit with red flesh.'}

def quiz(self):
    while (True):
        fruit, color = random.choice(list(self.fruits.items()))
        
        print("What color is the", fruit + "?")
        user_answer = input()
        if (user_answer.lower() == color):
            print("Correct!")
        else:
            print("Incorrect! The correct answer is:", color)
        
        option = int(input("Do you want to continue? (1 for Yes, 0 for No): "))
        if (option):
            break

print("Thank you for playing the Fruit Quiz!")
fq = FruitQuiz()
fq.quiz()