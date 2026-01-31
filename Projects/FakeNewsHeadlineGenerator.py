import random

subjects = [
    "Shahrukh khan",
    "Virat Kohli",
    "Rohit Sharma",
    "Salman Khan",
    "A Mumbai Cat",
    "A group of Monkeys",
    "Auto Rickshaw driver from Delhi"
]

actions = [
    "launches",
    "cancels",
    "dances with",
    "cats",
    "declares war on",
    "orders",
    "celebrates"
]

places_or_things = [
    "at Red Fort",
    "in Mumbai Local Train",
    "A plate of Samosa",
    "inside parliament",
    "at ganga ghat",
    "at India Gate",
    "At Chandigarh"
]

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)

    headline = f" BREAKING NEWS: {subject} {action} {place_or_thing} "
    print("\n" + headline)
    
    user_input = input("\n Do you want another headline? (yes/no)").strip()
    if user_input == "no":
        break

print("\n Thanks for using the fake news headline generator. Have a fun day")


