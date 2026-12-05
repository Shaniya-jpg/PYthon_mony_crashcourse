#q1
names=["Shafna","Raniya","Athulya","Binshitha"]
print(names[0])
print(names[1])
print(names[2])
print(names[3])

#q2
print(f"Hello, {names[0]}!")
print(f"Hello, {names[1]}!")
print(f"Hello, {names[2]}!")
print(f"Hello, {names[3]}!")

#q3
cars = ["BMW", "Audi", "Ford", "Tesla"]
cars[2]="Honda"
print(cars)
cars[0]="Mercedes"
print(cars)

#q4
cities = ["Delhi", "Mumbai"]
cities.append("Chennai")
print(cities)

languages = ["Python", "Java"]
languages.insert(1, "C++")
print(languages)

a = [1, 2]
b = [3, 4, 5]
a.extend(b)
print(a)

#q5
cars = ["BMW", "Audi", "Ford", "Tesla"]
del cars[2]
print(cars)

languages = ["Python", "Java", "C++"]
deleted=languages.pop()
print(languages)
print(deleted)

colors = ["red", "blue", "green", "blue"]
colors.remove("blue")
print(colors)

items = [1, 2, 3, 4]
print(items)
items.clear()
print("cleared:",items)

#If you could invite anyone, living or deceased, to dinner, who would you invite? Make a list that includes at least three people you’d like to invite to dinner. Then use your list to print a message to each person, inviting them to dinner.
guests=["Liam Payne","Harry Styles","Louis Tomlinson","Zayn Malik","Niall Horan"]
print(f"{guests[0]}, I'm inviting you to dinner.")
print(f"{guests[1]}, I'm inviting you to dinner.")
print(f"{guests[2]}, I'm inviting you to dinner.")
print(f"{guests[3]}, I'm inviting you to dinner.")
print(f"{guests[4]}, I'm inviting you to dinner.")

#You just heard that one of your guests can’t make the dinner, so you need to send out a new set of invitations. You’ll have to think of someone else to invite.
print(f"{guests[3]} can't make it to dinner.")
guests[3]="Robert Downey Jr."
print(f"{guests[0]}, I'm inviting you to dinner.")
print(f"{guests[1]}, I'm inviting you to dinner.")
print(f"{guests[2]}, I'm inviting you to dinner.")
print(f"{guests[3]}, I'm inviting you to dinner.")
print(f"{guests[4]}, I'm inviting you to dinner.")

#You just found a bigger dinner table, so now more space is available. Think of three more guests to invite to dinner.
guests.insert(0,"Chris Hemsworth")
guests.insert(3,"Chris Evans")
guests.append("Mark Ruffalo")
print(f"{guests[0]}, I'm inviting you to dinner.")
print(f"{guests[3]}, I'm inviting you to dinner.")
print(f"{guests[7]}, I'm inviting you to dinner.")

#You just found out that your new dinner table won’t arrive in time for the dinner, and you have space for only two guests.
print("Sorry, I can only invite two guests to dinner.")
name=guests.pop()
print(f"Sorry, {name}, but I can't invite you to dinner.")
name=guests.pop()
print(f"Sorry, {name}, but I can't invite you to dinner.")
name=guests.pop()
print(f"Sorry, {name}, but I can't invite you to dinner.")
name=guests.pop()
print(f"Sorry, {name}, but I can't invite you to dinner.")
name=guests.pop()
print(f"Sorry, {name}, but I can't invite you to dinner.")
name=guests.pop()
print(f"Sorry, {name}, but I can't invite you to dinner.")
print(f"{guests[0]}, you're still invited to dinner.")
print(f"{guests[1]}, you're still invited to dinner.")

guests.clear()
print(guests)