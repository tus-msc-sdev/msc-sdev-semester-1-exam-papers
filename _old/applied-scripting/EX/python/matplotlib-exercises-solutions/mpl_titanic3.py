"""
Exercise 3: Additional visualisations.

Reads titanic2.csv and shows four different types of plot in a 2 x 2 grid: a
pie chart, a bar chart, a histogram and a scatter plot.
"""

import matplotlib.pyplot as plt

# data structures for the visualisations
survival_dict = {"survived": 0, "died": 0}
ages_list = []
fares_list = []
pclass_dict = {"1": 0, "2": 0, "3": 0}

# open the file (deliberately leaving out exception handling, except where necessary)
with open("titanic2.csv") as data_file:
    data_file.readline()  # discard the column headers

    for line in data_file:
        # split the line into 7 variables
        survived, pclass, name, gender, age, fare, embarked = line.split(",")

        # try to convert the age to a decimal number (could be missing or invalid)
        try:
            age = float(age)
            ages_list.append(age)
            fares_list.append(float(fare))
        except ValueError:
            print("Missing or invalid age for passenger", name)

        # update the survival dictionary
        if survived == "0":
            survival_dict["died"] += 1
        else:
            survival_dict["survived"] += 1

        # update the passenger class dictionary
        pclass_dict[pclass] = pclass_dict.get(pclass, 0) + 1

# visualisations
# create the figure and axes: 2 rows, 2 columns
fig, axs = plt.subplots(2, 2, figsize=(12, 10))
fig.suptitle("The Titanic Data Set")

# Visualisation 1: axs[0, 0] - Pie Chart of Survival
axs[0, 0].set_title("Survival")
axs[0, 0].pie(survival_dict.values(), labels=survival_dict.keys(), autopct="%.0f%%")

# Visualisation 2: axs[0, 1] - Bar Chart of Passenger Class numbers
axs[0, 1].set_title("Passengers by Class")
axs[0, 1].set_xlabel("Passenger class")
axs[0, 1].set_ylabel("Number of passengers")
axs[0, 1].grid(axis="y")
axs[0, 1].bar(pclass_dict.keys(), pclass_dict.values())

# Visualisation 3: axs[1, 0] - Histogram of ages
axs[1, 0].set_title("Ages of Passengers")
axs[1, 0].set_xlabel("Age in years")
axs[1, 0].set_ylabel("Number of passengers")
axs[1, 0].grid(axis="y")
bins = range(0, int(max(ages_list)) + 10, 10)
axs[1, 0].set_xticks(bins)
axs[1, 0].hist(ages_list, bins, edgecolor="black")

# Visualisation 4: axs[1, 1] - Scatter plot of fare against age
axs[1, 1].set_title("Fare against Age")
axs[1, 1].set_xlabel("Age in years")
axs[1, 1].set_ylabel("Fare")
axs[1, 1].grid(axis="both")
axs[1, 1].scatter(x=ages_list, y=fares_list, marker=".", s=2)

# show the visualisations
plt.show()

# save the figure
fig.savefig("titanic3.png")
