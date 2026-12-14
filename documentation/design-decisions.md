# Digital Controller – Design Decisions

## 1. Project Information

**Project:** SWYNEX VLSI Design Internship – Task 02: Write Verilog

**Module Name:** Digital Controller

**Implementation Language:** Verilog HDL

## 2. Objective

The objective is to implement a small synthesizable digital controller using Verilog HDL and verify its functionality through simulation.

The implementation is based on the logic inferred from the supplied practice dataset used in Task 01.

## 3. Design Decisions

1. Verilog HDL is used for RTL implementation.
2. The design is kept modular and readable.
3. A separate testbench is used for functional verification.
4. Simulated outputs are compared against expected values.
5. Combinational logic is used because the supplied dataset does not specify a clock signal.
6. Reset is assumed to be active-high based on the inferred practice-data behavior.
7. All valid logic inputs are expected to be binary values (0 or 1).
8. Design assumptions and limitations are documented separately.

## 4. Controller Logic

The Boolean expression inferred from the supplied practice dataset is:

**Y = (~reset) & enable & input_a & input_b**

The output becomes HIGH only when:

- reset = 0
- enable = 1
- input_a = 1
- input_b = 1

For all other valid binary input combinations, the output is LOW.

## 5. Important Specification Note

The controller behavior was inferred from the supplied practice dataset used in Task 01.

The Boolean expression is not claimed to be an explicitly provided official controller specification. A different official specification would require reviewing and updating the implementation.

## 6. RTL Implementation

The design is implemented in:

`source/digital_controller.v`

The module contains:

- Four input signals: reset, enable, input_a and input_b.
- One output signal: expected_output.
- A combinational Boolean expression using a continuous assignment.

The RTL is intended to be synthesizable.

## 7. RTL Verification

The design was verified using:

- Icarus Verilog for compilation and simulation.
- A separate Verilog testbench.
- GTKWave for waveform inspection.

Five representative test cases were executed:

| Test | Description | Result |
|---|---|---|
| 1 | Normal operation | PASS |
| 2 | Reset active | PASS |
| 3 | Enable disabled | PASS |
| 4 | Input A disabled | PASS |
| 5 | Input B disabled | PASS |

**Total test cases:** 5

**Passed:** 5

**Failed:** 0

**Simulation Status:** PASSED

The generated waveform file is:

`simulation/controller.vcd`

## 8. CSV Validation

A separate Python validation program was used to check:

- Normal input.
- Missing or empty input.
- Constraint violation.

Validation results:

- Total cases: 3
- Passed: 3
- Failed: 0

The missing-input and invalid-input cases use clearly labelled synthetic examples.

CSV validation is performed separately from RTL simulation.

## 9. Verification Limitations

- Only five representative RTL test cases were executed.
- Exhaustive testing of all possible input combinations was not performed.
- Missing and invalid CSV inputs are handled by Python validation, not by the Verilog hardware module.
- No timing analysis or physical implementation was performed.
- Simulation does not establish physical silicon functionality.

## 10. Conclusion

The digital controller was implemented using synthesizable Verilog HDL and successfully verified using Icarus Verilog.

All five RTL simulation cases and all three Python CSV validation cases passed.

The implementation, testbench, waveform, validation results and design documentation are maintained in the project directory.