import random

subjects = [
    "Salman khan",
    "Aamir khan",
    "Shahrukh khan",
    "Prime minister narendra modi",
    "Virat Kohli",
    "A group of monkeys",
    "Auto rickshaw driver from rajasthan",
    "A group of college students"
]

actions = [
    "sultan of bollywood",
    "the best cricketer in the world",
    "the most influential person in india",
    "the most humble person in the world",
    "the most talented actor in bollywood",
    "the most hardworking person in the world",
    "the most generous person in the world",
    "the most intelligent person in the world",
    "going for a trip",
    "eating at a restaurant"
]

places_or_things = [
    "in mumbai",
    "in delhi",
    "in rajasthan",
    "in a village",
    "in a college",
    "in a park",
    "in a restaurant",
    "in a zoo",
    "in a mall",
    "in a market",
    "during ipl match",
    "inside parliament"
]



while True:

    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)


    headline = f" BREAKING NEWS: {subject} {action} {place_or_thing} "
    print("\n" + headline)

    user_input = input("\nPress Enter to generate another headline or type (no) to exit").strip().lower()
    if user_input.lower() == 'no':
        break


print("Thank you for using the headline generator!")
print("Goodbye!")