"""
Exercise 4: Stacked bar charts.

Reads titanic2.csv and shows two stacked bar charts side by side: the number of
passengers who survived and who died, by passenger class and by gender.
"""

import matplotlib.pyplot as plt

# survival by passenger class: index 0 is the number who died, index 1 who survived
survival_by_pclass = {"1": [0, 0], "2": [0, 0], "3": [0, 0]}

# survival by gender: index 0 is the number who died, index 1 who survived
survival_by_gender = {"female": [0, 0], "male": [0, 0]}

# open the file (deliberately leaving out exception handling, except where necessary)
with open("titanic2.csv") as data_file:
    data_file.readline()  # discard the column headers

    for line in data_file:
        # split the line into 7 variables
        survived, pclass, _, gender, _, _, _ = line.strip().split(",")
        # convert survived from string to int
        survived = int(survived)
        # update the dictionaries
        survival_by_pclass[pclass][survived] = survival_by_pclass[pclass][survived] + 1
        survival_by_gender[gender][survived] = survival_by_gender[gender][survived] + 1

# list comprehensions to get the numbers who died and survived
died_by_class_list = [value[0] for value in survival_by_pclass.values()]
survived_by_class_list = [value[1] for value in survival_by_pclass.values()]
died_by_gender_list = [value[0] for value in survival_by_gender.values()]
survived_by_gender_list = [value[1] for value in survival_by_gender.values()]

# visualisations
# create the figure and axes: 1 row, 2 columns, 10" x 5"
fig, axs = plt.subplots(1, 2, figsize=(10, 5))
fig.suptitle("Titanic Survival")

# Visualisation 1: axs[0] - Stacked Bar Chart of survival by passenger class
axs[0].set_title("Survival by Class")
axs[0].set_xlabel("Passenger class")
axs[0].set_ylabel("Number of passengers")
pclass_survived = axs[0].bar(
    survival_by_pclass.keys(), survived_by_class_list, label="Survived"
)
pclass_died = axs[0].bar(
    survival_by_pclass.keys(),
    died_by_class_list,
    bottom=survived_by_class_list,
    label="Died",
)
axs[0].legend(handles=[pclass_survived, pclass_died])

# Visualisation 2: axs[1] - Stacked Bar Chart of survival by gender
axs[1].set_title("Survival by Gender")
axs[1].set_xlabel("Gender")
axs[1].set_ylabel("Number of passengers")
gender_survived = axs[1].bar(
    survival_by_gender.keys(), survived_by_gender_list, label="Survived"
)
gender_died = axs[1].bar(
    survival_by_gender.keys(),
    died_by_gender_list,
    bottom=survived_by_gender_list,
    label="Died",
)
axs[1].legend(handles=[gender_survived, gender_died])

# show the visualisations
plt.show()

# save the figure
fig.savefig("titanic4.png")
