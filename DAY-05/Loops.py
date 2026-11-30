# for loop

# fruits= ["Apple","Mango" , "Orange"]

# for fruit in fruits:
#     print(fruit)
#     print(fruit + " pie")
    
# print(fruits)

student_scores = [12,43,56,64,76,32,34,57,89,65,43,22,99,77]

# total_score = sum(student_scores)

# sum = 0
# for score in student_scores:
#     sum+=score
# print(sum)

# print(max(student_scores))

max_score = 0
for score in student_scores:
    if score>max_score:
        max_score = score
        
print(max_score)