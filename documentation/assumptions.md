# Design Assumptions

## 1. Controller Logic

The controller logic is inferred from the supplied practice dataset used in Task 01.

The inferred Boolean expression is:

**Y = (~reset) & enable & input_a & input_b**

This is an inferred implementation based on the practice dataset. It is not claimed to be an explicitly provided official controller specification.

## 2. Reset Assumption

- Reset is assumed to be active-high.
- When reset = 1, the output is 0.
- When reset = 0, normal logic operation is allowed.
- Reset behavior is based on the observed practice-data pattern.

## 3. Clock Assumption

- The supplied dataset does not specify a clock signal.
- Therefore, the implementation uses combinational logic.
- No sequential or clocked behavior is assumed.
- The output responds to changes in the input signals through combinational logic.

## 4. Input Assumptions

The following input signals are used:

- `reset`
- `enable`
- `input_a`
- `input_b`

All valid logic inputs must contain binary values (0 or 1).

Missing or invalid input values are rejected by the separate Python validation program.

## 5. Output Assumption

- Output signal: `expected_output`
- Output is HIGH only when reset = 0 and enable = input_a = input_b = 1.
- Otherwise, output is LOW for valid binary inputs.
- The output behavior follows the inferred Boolean expression.

## 6. Data Validation Assumptions

Python validation is performed separately from RTL simulation.

The validation program checks:

- Normal input records.
- Missing or empty input fields.
- Invalid binary values.
- Required input fields.

Synthetic examples are used for missing-input and constraint-violation validation cases. They are clearly identified in the validation results.

## 7. Verification Assumptions

- RTL behavior is checked using Icarus Verilog.
- A separate Verilog testbench is used.
- Waveform output is inspected using GTKWave.
- CSV validation is performed using Python.
- Expected and observed outputs are compared during verification.
- Simulation results do not establish physical hardware performance.

## 8. Verification Coverage

- Five representative RTL test cases were executed.
- All five test cases passed.
- Three CSV validation cases were executed.
- All three CSV validation cases passed.
- Exhaustive testing of all possible input combinations was not performed.

## 9. Tools and Environment

The implementation and verification use:

- Visual Studio Code
- Verilog HDL
- Icarus Verilog
- GTKWave
- Python 3

## 10. Limitations

1. The implementation follows an inferred practice-data behavior.
2. The official controller specification has not been independently confirmed.
3. The design is combinational and does not include clocked behavior.
4. Missing and invalid CSV inputs are handled separately using Python.
5. Only representative RTL test cases were executed.
6. No timing analysis, physical design or hardware testing was performed.
7. Any different official controller specification would require design review and possible RTL changes.

## 11. Conclusion

These assumptions define the implementation and verification approach used for the SWYNEX VLSI Design Internship Task 02.

The assumptions are documented to make the design understandable, reproducible and transparent about its limitations.