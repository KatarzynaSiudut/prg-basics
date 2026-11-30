###
# Reads from file, line by line
#
with open('countries.txt', 'r') as file:
    number = 1 
    for line in file:
        print(number, line, end="")
        number += 1
    