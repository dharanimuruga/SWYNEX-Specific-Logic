# SWYNEX - Digital Controller Project

## 1. Project Overview
This project implements a simulated digital controller using Python.

## 2. Project Objective
To design, implement and validate digital controller logic using the given input data.

## 3. Inputs
- Reset
- Enable
- Input A
- Input B

## 4. Output
- Digital Controller Output

## 5. Logic Equation
Output = NOT Reset AND Enable AND Input A AND Input B

## 6. Logic Description
- When Reset = 1, Output = 0.
- When Enable = 0, Output = 0.
- When Input A = 0, Output = 0.
- When Input B = 0, Output = 0.
- When all conditions are satisfied, Output = 1.

## 7. Clock Assumptions
- No clock input is provided in the supplied data.
- The controller is implemented as combinational logic.
- Output depends only on the current inputs.
- No sequential behavior is modeled.

## 8. Reset Assumptions
- Reset is active HIGH.
- Reset = 1 forces Output to 0.
- Reset = 0 allows normal operation.
- Reset has priority over Enable and data inputs.

## 9. Project Files
- logic.py - Main controller logic.
- truth_table.py - Generates truth table.
- truth-table.csv - Generated truth table.
- validate.py - Validates supplied practice data.
- edge_tests.py - Tests missing and invalid inputs.
- validation-template.csv - Validation evidence.
- practice-data.csv - Supplied practice data.
- data-dictionary.csv - Supplied data definitions.

## 10. Validation Results
- Total test cases: 16
- Passed: 16
- Failed: 0
- Missing input test: PASS
- Invalid input test: PASS

## 11. Limitations
- This is a Python-based simulation.
- No physical hardware is connected.
- Clock timing is not tested.
- No FPGA or ASIC implementation is included.

## 12. Conclusion
The digital controller logic was implemented and tested successfully.
All 16 supplied practice test cases passed.
Additional missing input and invalid input tests were also performed.
# SWYNEX - Digital Controller Project

## 1. Project Overview
This project implements a simulated digital controller using Python.

## 2. Project Objective
To design, implement and validate digital controller logic using the given input data.

## 3. Inputs
- Reset
- Enable
- Input A
- Input B

## 4. Output
- Digital Controller Output

## 5. Logic Equation
Output = NOT Reset AND Enable AND Input A AND Input B

## 6. Logic Description
- When Reset = 1, Output = 0.
- When Enable = 0, Output = 0.
- When Input A = 0, Output = 0.
- When Input B = 0, Output = 0.
- When all conditions are satisfied, Output = 1.

## 7. Clock Assumptions
- No clock input is provided in the supplied data.
- The controller is implemented as combinational logic.
- Output depends only on the current inputs.
- No sequential behavior is modeled.

## 8. Reset Assumptions
- Reset is active HIGH.
- Reset = 1 forces Output to 0.
- Reset = 0 allows normal operation.
- Reset has priority over Enable and data inputs.

## 9. Project Files
- logic.py - Main controller logic.
- truth_table.py - Generates truth table.
- truth-table.csv - Generated truth table.
- validate.py - Validates supplied practice data.
- edge_tests.py - Tests missing and invalid inputs.
- validation-template.csv - Validation evidence.
- practice-data.csv - Supplied practice data.
- data-dictionary.csv - Supplied data definitions.

## 10. Validation Results
- Total test cases: 16
- Passed: 16
- Failed: 0
- Missing input test: PASS
- Invalid input test: PASS

## 11. Limitations
- This is a Python-based simulation.
- No physical hardware is connected.
- Clock timing is not tested.
- No FPGA or ASIC implementation is included.

## 12. Conclusion
The digital controller logic was implemented and tested successfully.
All 16 supplied practice test cases passed.
Additional missing input and invalid input tests were also performed.
## 13. Tools and Execution Steps

- Programming Language: Python 3
- Editor: Visual Studio Code
- Data Format: CSV
- No external Python libraries are required.

### Steps to Run

1. Open the project folder in VS Code.
2. Open the terminal in the project folder.
3. Generate the truth table:
   `py truth_table.py`
4. Validate the supplied data:
   `py validate.py`
5. Run additional edge tests:
   `py edge_tests.py`
   ## 14. Truth Table

| Reset | Enable | Input A | Input B | Output |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 0 |
| 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 | 0 |
| 1 | 0 | 1 | 1 | 0 |
| 1 | 1 | 0 | 0 | 0 |
| 1 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 0 | 0 |
| 1 | 1 | 1 | 1 | 0 |
## 15. Validation Evidence

| Test Case | Inputs | Expected Output | Observed Output | Result |
|---|---|---|---|---|
| T01 | Reset=0, Enable=1, A=1, B=1 | 1 | 1 | PASS |
| T02 | Reset=1, Enable=1, A=1, B=1 | 0 | 0 | PASS |
| T03 | Reset=0, Enable=0, A=1, B=1 | 0 | 0 | PASS |

The supplied dataset validation completed with:
- Total: 16
- Passed: 16
- Failed: 0
## 16. Sample Data Note

The supplied practice data is synthetic sample data used only for learning and testing purposes. It does not represent a real-world hardware system.

## 17. Invalid Input Handling

- Missing input values are treated as INVALID INPUT.
- Non-binary input values (values other than 0 or 1) are treated as INVALID INPUT.
- Invalid inputs are not treated as normal logic output.
