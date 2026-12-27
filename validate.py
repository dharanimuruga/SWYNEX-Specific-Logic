import csv

def digital_controller(reset, enable, input_a, input_b):
    return int((not reset) and enable and input_a and input_b)

total = 0
passed = 0

with open("practice-data.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        reset = int(row["reset"])
        enable = int(row["enable"])
        a = int(row["input_a"])
        b = int(row["input_b"])

        expected = int(row["expected_output"])
        observed = digital_controller(reset, enable, a, b)

        total += 1

        if expected == observed:
            passed += 1
            status = "PASS"
        else:
            status = "FAIL"

        print(row["case_id"], status,
              "Expected:", expected,
              "Observed:", observed)

print("\nVALIDATION SUMMARY")
print("Total Cases:", total)
print("Passed:", passed)
print("Failed:", total - passed)