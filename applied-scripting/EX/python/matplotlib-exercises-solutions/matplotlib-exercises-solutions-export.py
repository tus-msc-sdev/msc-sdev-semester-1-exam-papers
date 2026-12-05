#!/usr/bin/env python
# coding: utf-8

# # Data Visualisation with Matplotlib: sample solutions
# 
# The object-oriented interface is used throughout: `plt` appears only in `plt.subplots()` and `plt.show()`, and everything else is a method of `fig` or `ax`.
# 
# The programs are the `.py` files in this folder, and are the files to upload. The data files `titanic2.csv` and `net_data.csv` must be in the same folder.

# ## Exercise 1: Box plots of the ages of survivors and non-survivors
# 
# One box plot for the passengers who died and one for those who survived, with the mean lines.

# In[1]:


import matplotlib.pyplot as plt

# dictionary of ages by survival
ages_by_survival = {"survived": [], "died": []}

# open the file (deliberately leaving out exception handling, except where necessary)
with open("titanic2.csv") as data_file:
    data_file.readline()  # discard the column headers

    for line in data_file:
        # split the line into 7 variables
        survived, pclass, name, gender, age, fare, embarked = line.split(",")

        # try to convert the age to a decimal number (could be missing or invalid)
        try:
            age = float(age)

            # update the dictionary
            if survived == "0":
                ages_by_survival["died"].append(age)
            else:
                ages_by_survival["survived"].append(age)
        except ValueError:
            print("Missing or invalid age for passenger", name)


# visualisations
# create the figure and axes
fig, ax = plt.subplots()

# set the title for the visualisation
ax.set_title("Age Comparison of Survivors vs Non-Survivors")

# set the label for the y-axis
ax.set_ylabel("Age (years)")

# display horizontal gridlines
ax.grid(axis="y")

# display multiple box plots using the dictionary
ax.boxplot(
    ages_by_survival.values(),
    tick_labels=ages_by_survival.keys(),
    showmeans=True,
    meanline=True,
)

# show the visualisation
plt.show()

# save the figure
fig.savefig("titanic1.png")


# ## Exercise 2: Pie charts of survival
# 
# Three pie charts in one row: survivors by gender, by passenger class and by port of embarkation.

# In[2]:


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


# ## Exercise 3: Additional visualisations
# 
# A pie chart, bar chart, histogram and scatter plot in a 2 x 2 grid.

# In[3]:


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


# ## Exercise 4: Stacked bar charts
# 
# Survival by passenger class and by gender, as two stacked bar charts in a 1 x 2 grid.

# In[4]:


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


# ## Part 2: Network intrusions data set
# 
# Eight visualisations in a 4 x 2 grid, 18" x 30".

# In[5]:


import matplotlib.pyplot as plt

# data structures for the visualisations
events_dict = {}  # line
duration_list = []  # hist
protocol_dict = {}  # bar
event_type_dict = {}  # pie
sPackets_list = []  # box, violin, line and scatter
rPackets_list = []
sPackets_dict = {}  # line
rPackets_dict = {}

try:
    with open("net_data.csv") as data_file:
        _ = data_file.readline()  # read the header row

        # minute, protocol, duration, sPackets, rPackets, event_type
        for line in data_file:
            try:
                minute, protocol, duration, sPackets, rPackets, event_type = (
                    line.strip().split(",")
                )
                events_dict[minute] = events_dict.get(minute, 0) + 1
                duration_list.append(float(duration))
                sPackets_list.append(float(sPackets))
                rPackets_list.append(float(rPackets))
                protocol_dict[protocol] = protocol_dict.get(protocol, 0) + 1
                event_type_dict[event_type] = event_type_dict.get(event_type, 0) + 1

                if minute in sPackets_dict:
                    sPackets_dict[minute].append(float(sPackets))
                else:
                    sPackets_dict[minute] = [float(sPackets)]
                if minute in rPackets_dict:
                    rPackets_dict[minute].append(float(rPackets))
                else:
                    rPackets_dict[minute] = [float(rPackets)]
            except ValueError:
                print(f"Unable to split {line.strip()}, skipping")

        avg_sPackets_list = [
            sum(sPackets_dict[minute]) / len(sPackets_dict[minute])
            for minute in sorted(sPackets_dict)
        ]
        avg_rPackets_list = [
            sum(rPackets_dict[minute]) / len(rPackets_dict[minute])
            for minute in sorted(rPackets_dict)
        ]

    # Visualisations

    # (a) the figure and axes: 4 rows, 2 columns, 18" x 30", with a title
    fig, axs = plt.subplots(4, 2, figsize=(18, 30))
    fig.suptitle("Network Intrusions Data Set: Events over 10 Minutes", fontsize=20)

    # (b) 1. line plot of the number of events each minute
    axs[0, 0].set_title("Number of Events each Minute")
    axs[0, 0].set_xlabel("Minute")
    axs[0, 0].set_ylabel("Number of events")
    axs[0, 0].grid(axis="both")
    axs[0, 0].plot(events_dict.keys(), events_dict.values())

    # 2. histogram of the event durations, in intervals of 0.05 seconds
    axs[0, 1].set_title("Duration of Events")
    axs[0, 1].set_xlabel("Duration (seconds)")
    axs[0, 1].set_ylabel("Number of events")
    axs[0, 1].grid(axis="y")
    duration_bins = [i / 20 for i in range(0, 11)]
    axs[0, 1].hist(duration_list, duration_bins, edgecolor="black")

    # 3. pie chart of the event types, with percentages
    axs[1, 0].set_title("Event Types")
    axs[1, 0].pie(
        event_type_dict.values(), labels=event_type_dict.keys(), autopct="%.1f%%"
    )

    # 4. vertical bar chart of the protocols
    axs[1, 1].set_title("Events by Protocol")
    axs[1, 1].set_xlabel("Protocol")
    axs[1, 1].set_ylabel("Number of events")
    axs[1, 1].grid(axis="y")
    axs[1, 1].bar(protocol_dict.keys(), protocol_dict.values())

    # 5. box plots of the sent and received packets, with the mean lines
    axs[2, 0].set_title("Box Plots of Sent and Received Packets")
    axs[2, 0].set_ylabel("Number of packets")
    axs[2, 0].grid(axis="y")
    axs[2, 0].boxplot(
        [sPackets_list, rPackets_list],
        tick_labels=["Sent", "Received"],
        showmeans=True,
        meanline=True,
    )

    # 6. violin plots of the sent and received packets, with the mean lines
    axs[2, 1].set_title("Violin Plots of Sent and Received Packets")
    axs[2, 1].set_ylabel("Number of packets")
    axs[2, 1].grid(axis="y")
    axs[2, 1].violinplot([sPackets_list, rPackets_list], showmeans=True)
    axs[2, 1].set_xticks([1, 2])
    axs[2, 1].set_xticklabels(["Sent", "Received"])

    # 7. scatter plot of the received packets against the sent packets
    axs[3, 0].set_title("Received Packets against Sent Packets")
    axs[3, 0].set_xlabel("Sent packets")
    axs[3, 0].set_ylabel("Received packets")
    axs[3, 0].grid(axis="both")
    axs[3, 0].scatter(x=sPackets_list, y=rPackets_list, s=2)

    # 8. line plots of the average sent and received packets each minute
    axs[3, 1].set_title("Average Packets per Event each Minute")
    axs[3, 1].set_xlabel("Minute")
    axs[3, 1].set_ylabel("Average number of packets")
    axs[3, 1].grid(axis="both")
    axs[3, 1].plot(sorted(sPackets_dict), avg_sPackets_list, label="Sent")
    axs[3, 1].plot(sorted(rPackets_dict), avg_rPackets_list, label="Received")
    axs[3, 1].legend()

    # show the visualisations
    plt.show()

    # save the figure
    fig.savefig("net_viz.png")

except FileNotFoundError:
    print("Unable to open file net_data.csv")

