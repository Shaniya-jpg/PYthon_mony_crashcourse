#conditional statements

#q1 - Weather Recommendation System

weather="rainy"
if(weather=="sunny"):
    print("Wear sunglasses")
elif(weather=="rainy"):
    print("Carry an umbrella")
elif(weather=="cloudy"):
    print("A perfect day for a walk")
elif(weather=="windy"):
    print("Be careful outside")
else:
    print("Unknown weather")

#q2 - Age-Based Movie Ticket System

age=62
if(age<5):
    print("Free entry")
elif(age<=12):
    print("$100")
elif(age<=59):
    print("$200")
elif(age>=60):
    print("$120")
else:
    print("Invalid age")

#q3 - Electricity Bill Category

unit=200
if(unit<=100):
    print("Low consumption")
elif(unit<=200):
    print("Medium consumption")
elif(unit<=300):
    print("High consumption")
else:
    print("Very high consumption")

#q4 - Student Performance Checker

score=120
if(score>=90 and score<=100):
    print("Excellent performance")
elif(score>=75 and score<90):
    print("Very good performance")
elif(score>=60 and score<75):
    print("Good performance")
elif(score>=40 and score<60):
    print("Needs improvement")
elif(score<40 and score>=0):
    print("Failed")
else:
    print("Invalid score")