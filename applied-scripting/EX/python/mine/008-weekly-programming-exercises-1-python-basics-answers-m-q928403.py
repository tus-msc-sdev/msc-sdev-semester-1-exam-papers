"""
Quiz
"""

import math

# Question 1 - Transform snake_case to camelCase
# Student ID: A00349034

snake_input = input("Enter the variable name in snake_case: ")

words = snake_input.replace("_", " ")
words = words.title()
camel_case = words.replace(" ", "")
camel_case = camel_case[:1].lower() + camel_case[1:]

print(f"The equivalent variable name in camelCase is: {camel_case}")

# Question 2 - Superhero name
# Student ID: A00349034

colour = input("Enter the name of your favourite colour: ")
animal_name = input("Enter the name of your favourite animal: ")

superhero_name = f"{colour.capitalize()} {animal_name.capitalize()}"

print(f"Your Superhero Name is: {superhero_name}")

# Question 3 - Username from full name
# Student ID: A00349034

fullname = input("Enter your first and last names, separated by a space: ")
firstname, lastname = fullname.split()

username = (firstname + lastname[0]).lower()

print(f"Your username is: {username}")

# Question 3 - Username from full name
# Student ID: A00349034

# Assumption: the prompt asks for "first and last names", not middle names.
# Everything after the first word is therefore treated as the last name,
# which may be more than one word (e.g. a married or double-barrelled name
# such as "Mary Wolf Green"). The username uses the first initial of that
# whole last name, so "Mary Wolf Green" gives "maryw".

fullname = input("Enter your first and last names, separated by a space: ")
firstname, *lastnames = fullname.split()

username = (firstname + lastnames[0][0]).lower()

print(f"Your username is: {username}")

# Question 4 - Convert Feet and inches to metres
# Student ID: A00349034

INCHES_PER_FOOT = 12
CM_PER_INCH = 2.54
CM_PER_METRE = 100

feet = float(input("Enter the number of feet: "))
inches = float(input("Enter the number of inches: "))

total_inches = feet * INCHES_PER_FOOT + inches
centimetres = total_inches * CM_PER_INCH
metres = centimetres / CM_PER_METRE

print(f"The distance in metres is {metres:.4f} metres")

# Question 5 - TCP throughput limit
# Student ID: A00349034

mss = int(input("Enter the maximum segment size: "))
rtt = float(input("Enter the round-trip time: "))
p_loss = float(input("Enter the probability of packet loss: "))

limit = mss / (rtt * math.sqrt(p_loss))

print(f"Limit is {limit:.2f}")

# Question 5 - TCP throughput limit
# Student ID: A00349034

from math import sqrt

max_segment_size = int(input("Enter the maximum segment size: "))
round_trip_time = float(input("Enter the round-trip time: "))
probability_loss = float(input("Enter the probability of packet loss: "))

throughput_limit = max_segment_size / (round_trip_time * sqrt(probability_loss))

print(f"Limit is {throughput_limit:.2f}")
