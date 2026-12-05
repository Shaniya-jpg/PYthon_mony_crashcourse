# alien-color

alien_color="green"

#1

if(alien_color=="green"):
    print("You earned 5 points")

#2
if(alien_color=="green"):
    print("You earned 5 points")
else:
    print("You earned 10 points")

#3
if(alien_color=="green"):
    print("You earned 5 points")
elif(alien_color=="yellow"):
    print("You earned 10 points")
elif(alien_color=="red"):
    print("You earned 15 points")
else:
    print("Invalid")

#Stages of Life
age=12
if (age<2):
    print("baby")
elif (age<4):
    print("toddler")
elif (age<13):
    print("kid")
elif (age<20):
    print("teenager")
elif (age<65):
    print("adult")
else:
    print("elder")

#Favorite Fruit
fav_fruits=["apple","banana","mango","grapes","lichi"]
if "apple" in fav_fruits:
    print("You really like apple!")
if "kiwi" in fav_fruits:
    print("You really like kiwi!")
if "guava" in fav_fruits:
    print("You really like guava!")
if "orange" in fav_fruits:
    print("You really like orange!")
if "mango" in fav_fruits:
    print("You really like mango!")

#Pizza toppings
#Checking for a Special Item
requested_toppings = ["chicken", "olives", "pepperoni", "cheese"]

if "pepperoni" in requested_toppings:
    print("Add extra pepperoni to the pizza!")

#Checking the List Is NOT Empty
requested_toppings = []
if requested_toppings:
    for topping in requested_toppings:
        print(f"Adding {topping}.")
else:
    print("Are you sure you want a plain pizza?")

#Checking availability of requested items using multiple lists
available_toppings = ["mushrooms", "olives", "green peppers", "pepperoni", "pineapple", "extra cheese","paneer"]
requested_toppings = ["pepperoni", "chicken","corn"]

for topping in requested_toppings:
    if topping in available_toppings:
        print(f"Adding {topping}...")
    else:
        print(f"Sorry, {topping} is not available.")

#Mini Assignment
available_items = ['burger', 'fries', 'pizza', 'sandwich', 'pasta']
requested_items = ['pizza',  'burger', 'ice cream']
for item in requested_items:
    if item in available_items:
        print(f"{item} is available.")
    else:
        print(f"{item} is not available.")
    if item == "pizza":
        print("Pizza is available. Enjoy your meal!")
    if requested_items:
        print("Order Completed.")
    else:
        print("Your order is empty. Please select items to order.")