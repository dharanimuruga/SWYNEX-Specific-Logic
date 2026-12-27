import csv
from itertools import product

def digital_controller(reset, enable, input_a, input_b):
    return int((not reset) and enable and input_a and input_b)

with open("truth-table.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "reset", "enable", "input_a",
        "input_b", "output"
    ])

    for reset, enable, a, b in product([0, 1], repeat=4):
        output = digital_controller(reset, enable, a, b)
        writer.writerow([reset, enable, a, b, output])

print("Truth Table Created Successfully!")