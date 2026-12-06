import random

# Problem 1
# Create a list of 4 car brands.
# Print the first and last.
# Then add another brand using append() and print the updated list.

car_brands = ["Ford", "Tesla", "Chevorlate", "Lexus"]
print(car_brands[0], car_brands[len(car_brands) - 1])
car_brands.append("Toyota")

# Problem 2
# Create a list of 5 numbers.
# Print the number at index 2.
# Then insert a new number at index 2 and print the updated list.

numbers = ["1", "2", "3", "4", "5"]
print(numbers[2])
numbers.insert(2, 2.5)
print(numbers)

# Problem 3
# Create a list of 3 cities.
# Print the length of the list.
# Then use a for loop to print each city.

cities = ["AMERICA", "UNITED STATES OF AMERICA", "U.S.A."]
length = len(cities)
for i in range(length):
    print(cities[i])

# Problem 4
# Create a list of 6 file extensions.
# Print a random one.
# Then pop one at index 3 and print the updated list.

file_extensions = ["AdBlock", "ABCGrammer", "DuckDuckGoSearch", "BananaApples", "ChickenFlavoredBrowsing", "DarkMode"]
print(file_extensions[random.randint(0, len(file_extensions))])

# Problem 5
# Create a list of 8 names.
# Print the one at the middle index using len().
# Then use a for loop to print all the names.

names = ["Alice", "John", "Bob", "Billy", "Joe", "Gale", "Peter", "Ethan"]
print(names[(len(names) / 2) - 1])
for i in range(len(names)):
    print(names[i])