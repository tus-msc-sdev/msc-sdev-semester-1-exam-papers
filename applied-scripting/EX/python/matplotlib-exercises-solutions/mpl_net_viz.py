"""
Part 2: Network intrusions data set.

Reads net_data.csv and shows eight visualisations in a 4 x 2 grid, using only
matplotlib and its object-oriented interface.
"""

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
