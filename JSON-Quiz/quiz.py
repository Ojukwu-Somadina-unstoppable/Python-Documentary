import json
import time
import random
with open("raw_data", "r")as file:
    q = json.load(file)

score = 0
length = len(q)
random.shuffle(q)
for questions in q:
    print(questions["questions"], questions["options"])
    user = input("Answer: ").strip().upper()
    if user == questions["answer"]:
        print("Correct!")
        score += 1
        print()
    else:
        print(f"Wrong!, The correct answer is:", questions["answer"])
        print()

for i in range(5, -1,-1):
    print(f"Results in {i}...", end = "\r")
    time.sleep(1)
print(" "*30)

average = (score/length) * 100
print(f"Your score: {score}/{length}")
print(f"Average score: {average:.2f}")
