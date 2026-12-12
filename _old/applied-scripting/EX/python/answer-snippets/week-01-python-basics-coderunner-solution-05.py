# Extracted from week-01-python-basics-coderunner-solution.md; see that file for question context.
# Question 5 - TCP throughput limit
# Student ID: A00349034

from math import sqrt

max_segment_size = int(input("Enter the maximum segment size: "))
round_trip_time = float(input("Enter the round-trip time: "))
probability_loss = float(input("Enter the probability of packet loss: "))

throughput_limit = max_segment_size / (round_trip_time * sqrt(probability_loss))

print(f"Limit is {throughput_limit:.2f}")
