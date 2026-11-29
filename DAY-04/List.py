# states_of_india = ["UP","UK","GUJARAT"]
# print(states_of_india[1])
# print(states_of_india[-1])
# states_of_india[2] = "Chennai"
# states_of_india.append("Aman")
# print(states_of_india)

import random
friends = ["Aman","Karan","Vansh","Lavanya","Sneha"]

print(random.choice(friends))

random_index = random.randint(0,4)
print(friends[random_index])

fruits = ["A","b","C","D"]
vegetables = ["1","2","3","4"]
print(fruits,vegetables)

dirty_dozen = [fruits,vegetables]
print(dirty_dozen)

print(dirty_dozen[0])
print(dirty_dozen[1])

print(dirty_dozen[1][2])
print(dirty_dozen[1][3])

