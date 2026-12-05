"""
Exercise 2: Pie charts of survival.

Reads titanic2.csv and shows three pie charts in one row: the passengers who
survived, by gender, by passenger class and by port of embarkation.
"""

import matplotlib.pyplot as plt

# dictionaries of the passengers who survived
survival_by_gender = {}
survival_by_pclass = {}
survival_by_port = {}

# open the file (deliberately leaving out exception handling, except where necessary)
with open("titanic2.csv") as data_file:
    data_file.readline()  # discard the column headers

    for line in data_file:
        # split the line into 7 variables
        survived, pclass, name, gender, age, fare, embarked = line.strip().split(",")

        # update the dictionaries
        if survived == "1":
            survival_by_gender[gender] = survival_by_gender.get(gender, 0) + 1
            survival_by_pclass[pclass] = survival_by_pclass.get(pclass, 0) + 1
            if embarked:
                survival_by_port[embarked] = survival_by_port.get(embarked, 0) + 1

# visualisations
# create the figure and axes: 1 row, 3 columns
fig, axs = plt.subplots(1, 3, figsize=(15, 10))
fig.suptitle("Titanic Survivors")

# Visualisation 1: axs[0] - Pie Chart of Survivors by Gender
axs[0].set_title("Survivors by Gender")
axs[0].pie(
    survival_by_gender.values(), labels=survival_by_gender.keys(), autopct="%.0f%%"
)

# Visualisation 2: axs[1] - Pie Chart of Survivors by Pclass
axs[1].set_title("Survivors by Passenger Class")
axs[1].pie(
    survival_by_pclass.values(), labels=survival_by_pclass.keys(), autopct="%.0f%%"
)

# Visualisation 3: axs[2] - Pie Chart of Survivors by Port of Embarkation
axs[2].set_title("Survivors by Port of Embarkation")
axs[2].pie(survival_by_port.values(), labels=survival_by_port.keys(), autopct="%.0f%%")

# show the visualisation
plt.show()

# save the figure
fig.savefig("titanic2.png")
