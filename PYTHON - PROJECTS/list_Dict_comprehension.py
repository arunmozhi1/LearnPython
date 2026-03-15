import random
num = [1, 2, 3]
new_item = [n * 2 for n in num]
print(new_item)

var = [name.lower() for name in (input ("Press Enter your name: "))]
print (var)

name = ["Arun", "Ravi", "Raj", "Banu", "Anu", "Siddhu"]
score_card = {name:random.randint(1,100) for name in name}
print (f"Score Card: {score_card}")

passed_students = {student:score for (student,score) in score_card.items() if score >= 50}
print (f"Passed Students: {passed_students}")

