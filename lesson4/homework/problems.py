import random

# Problem 1
# Create a list of 3 operating systems.
# Print the last one using len().
# Then reverse the list and print it.
operating_systems = ["Windows", "Chrome", "Linux"]
print(operating_systems[len(operating_systems) - 1])
operating_systems.reverse()
print(operating_systems)

# Problem 2
# Create a list of 4 school subjects.
# Print the second subject.
# Then sort them alphabetically and print the result.
subjects = ["Math", "Science", "ELA", "History"]
print(subjects[1])
subjects.sort()
print(subjects)

# Problem 3 
# Create a list of 5 error codes.
# Print how many there are.
# Then use a for loop to print each error code.
error_codes = ["404", "1016", "303", "101"]
print(len(error_codes))
for i in range(len(error_codes)):
    print(error_codes[i])

# Problem 4 
# Create a list of 2 programming languages.
# Print a random one.
# Then append another language and print the list.
programming_languages = ["Python", "HTML"]
print(programming_languages[random.randint(0, 1)])
programming_languages.append("Javascript")
print(programming_languages)

# Problem 5
# Create a list of 6 passwords.
# Print the one in the middle using len().
# Then remove the first password in the list and print it.
passwords = ["12345", "Apple", "Secret", "Password", "Hacking", "Gamer123"]
print(passwords[len(passwords) // 2])
passwords.remove(passwords[0])
print(passwords)