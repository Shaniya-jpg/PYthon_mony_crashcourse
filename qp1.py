#q1
name="Shaniya"
age=20
city="Kozhikode"
print(f"My name is {name}, I am {age} years old and I live in {city}.")

#q2
first_name="John"
last_name="Doe"
print(f"{first_name} {last_name}")
last_name="Smith"
print(f"{first_name} {last_name}")

#q3
txt="python programming is interesting"
print(txt)
print(txt.title())
print(txt.upper())
print(txt.capitalize())

#q4
a=" Welcome to Python Programming "
print(a.strip())
print(a.lstrip())
print(a.rstrip())

#q5
name=" RaHuL KuMaR "
em=name.strip()
em=name.lower()
em=em.replace(" ","")
print(em+"@gmail.com")

#q6
a="I love Java programming"
print(len(a))
print(len(a.replace(" ","")))
print(a.count("a"))

#q7
a="I love Java programming"
print(len(a))
print(len(a.replace(" ","")))
print(a.count("a"))

#q8
name="Shaniya"
year=2024
dept="BCA"
print(f"{name.upper()}_{year}_{dept}")

#q9
product="laptop"
brand="hp"
price=50000
print(f"The {brand}{product} is available for Rs.{price}.")

#q10
fname="John"
lname="Doe"
print(fname.lower()+"_"+lname.lower())

#q11
str=" PYTHON PROGRAMMING "
clean=str.strip()
print(clean)
clean=clean.lower()
print(clean)
clean=clean.title()
print(clean)

#q12
first="Muhammed"
middle="Ali"
last="Yaseen"
print(f"{first[0].upper()}.{middle[0].upper()}.{last[0].upper()}")

#q13
product = "Notebook"
quantity = 3
price = 50
print(f"You purchased {quantity} {product}s at {price} each. Total amount: {quantity * price}.")

#q14
house = "Al Ruby"
street = "kettilparamb"
city = "Kozhikode"
state = "Kerala"

print(f"My address is {house}, {street}, {city}, {state}.")

print("City:", city.upper())
print("State:", state.upper())

#q15
str="Python Programming for Beginners"
print("#" + str.title().replace(" ", ""))

#q16
password="Python12345"
print(len(password))
print("*" * len(password))

#q17
username = "  Rahul  "
course = "Python"
trainer = "Alex"

username = username.strip()

print(f"Hello {username}! Welcome to the {course} course. Your trainer is {trainer}.")

#q18

#q19
sentence = "Python is easy and Python is powerful"

print(len(sentence))
print(sentence.count("Python"))
print(sentence.replace("easy", "simple"))
print(sentence.upper())

#q20
name = "Muhammed Yaseen"
age = 22
course = "Python Programming"
email = "yaseen@mail.com"
city = "Kozhikode"
print("===============================")
print("        STUDENT PROFILE")
print("===============================")
print(f"Name      : {name}")
print(f"Age       : {age}")
print(f"Course    : {course}")
print(f"Email     : {email}")
print(f"City      : {city}")
print("===============================")