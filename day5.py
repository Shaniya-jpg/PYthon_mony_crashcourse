student_details=("Alice", 20, 85.5)
print(student_details)
student_details=("Alice", 21, 85.5)
print(student_details)

#unpacking
name, age, marks = student_details
print(name)
print(age)
print(marks)

#testyourself
#Buffet
print("Old Menu:")
buffet_foods=("salad","pasta","pizza","ice cream","fruit")
for food in buffet_foods:
    print(food)

print("\nNew Menu:")
buffet_foods=("pizza","ice cream","fruit","soup","steak")
for food in buffet_foods:
    print(food)