# Dungeon Meshi word game
# Word game where you create a dungeon story by filling in blanks with random words.

adjective1 = input("Enter an adjective (description): ")
monster = input("Enter a monster: ")
food = input("Enter a food: ")
character = input("Enter a character name: ")
verb1 = input("Enter a verb ending with 'ing': ")
adjective2 = input("Enter another adjective: ")
place = input("Enter a place in the dungeon: ")
weapon = input("Enter a weapon or item: ")

print(f"Today, {character} entered a {adjective1} dungeon.")
print(f"Inside the {place}, they found a giant {monster}.")
print(f"Instead of running away, they started {verb1}.")
print(f"Marcille screamed because the {monster} looked very {adjective2}.")
print(f"Senshi pulled out his {weapon} and cooked the monster into {food}.")
print(f"In the end, everyone ate the {food} and continued deeper into the dungeon.")
