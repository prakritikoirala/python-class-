fruits = ["apple", "banana", "mango"]       # list
point = (10, 50)                            # tuple
student = {"name": "Prakriti", "age": 20}   # dictionary
numbers = {1.2, 2, 3.3}                     # set

print(fruits[0])            # apple
fruits.append("orange")
print(fruits)               # ['apple', 'banana', 'mango', 'orange']

print(point[1])             # 50
print(student["name"])      # Prakriti
student["city"] = "Pokhara"
print(student)              # {'name': 'Prakriti', 'age': 20, 'city': 'Pokhara'}
print(numbers)              # {1.2, 2, 3.3} (order may vary)