# SWYNEX VLSI Design Internship – Task 02
## Write Verilog: Digital Controller

### 1. Project Overview

This project implements a small synthesizable digital controller using Verilog HDL as part of the SWYNEX Technologies VLSI Design Internship.

The design is based on the logic inferred from the practice dataset used in Task 01. The implementation is verified using a Verilog testbench and CSV validation using Python.

### 2. Project Objective

- Implement a synthesizable digital logic module.
- Use the supplied practice dataset.
- Verify the design using simulation.
- Validate normal, missing-input and invalid-input cases.
- Maintain original input files, working copies and validation evidence.

### 3. Design Logic

The inferred Boolean expression is:

**Y = (~reset) & enable & input_a & input_b**

The output becomes HIGH only when:
- Reset = 0
- Enable = 1
- Input A = 1
- Input B = 1

For all other valid binary input combinations, the output is LOW.

**Important specification note:** This logic is inferred from the supplied practice dataset; it is not presented as an explicitly provided official controller specification.

### 4. Input and Output Description

| Signal | Direction | Description |
|---|---|---|
| reset | Input | Active-high reset |
| enable | Input | Enables operation |
| input_a | Input | First logic input |
| input_b | Input | Second logic input |
| expected_output | Output | Controller output |

### 5. Tools Used

- Visual Studio Code
- Verilog HDL
- Icarus Verilog
- GTKWave
- Python 3

### 6. Project Structure

```text
SWYNEX_VLSI_Task02/
├── original_data/
│   ├── practice-data (1).csv
│   ├── data-dictionary (1).csv
│   └── validation-template (2).csv
├── working_data/
│   ├── practice-data.csv
│   ├── data-dictionary.csv
│   └── validation-template.csv
├── documentation/
│   ├── design-decisions.md
│   └── assumptions.md
├── source/
│   ├── digital_controller.v
│   └── validate_task02.py
├── testbench/
│   └── digital_controller_tb.v
├── simulation/
│   ├── controller_sim
│   └── controller.vcd
├── evidence/
│   ├── simulation-results.txt
│   ├── csv-validation-results.txt
│   ├── waveform-output.png
│   └── csv-validation.png
└── README.md
```

### 7. RTL Simulation Results

The Verilog module was compiled and simulated using Icarus Verilog.

Five representative test cases were executed:

| Test | Description | Result |
|---|---|---|
| 1 | Normal operation | PASS |
| 2 | Reset active | PASS |
| 3 | Enable disabled | PASS |
| 4 | Input A disabled | PASS |
| 5 | Input B disabled | PASS |

**Total Passed: 5**

**Total Failed: 0**

**Simulation Status: PASSED**

### 8. CSV Validation Results

Python validation was performed for three cases:

| Test ID | Validation Case | Result |
|---|---|---|
| T01 | Normal input | PASS |
| T02 | Missing or empty input | PASS |
| T03 | Constraint violation | PASS |

**Total Passed: 3**

**Total Failed: 0**

**CSV Validation Status: PASSED**

T02 and T03 use clearly labelled synthetic examples.

### 9. Simulation Commands

Compile the Verilog design:

```powershell
iverilog -o simulation/controller_sim source/digital_controller.v testbench/digital_controller_tb.v
```

Run the simulation:

```powershell
vvp simulation/controller_sim
```

Run CSV validation:

```powershell
python source/validate_task02.py
```

Open the generated `controller.vcd` file in GTKWave to inspect signal transitions.

### 10. Design Assumptions and Limitations

- Reset is assumed to be active-high.
- The design is combinational because no clock signal is specified in the supplied dataset.
- All valid logic inputs are expected to be binary values (0 or 1).
- Missing and invalid CSV fields are checked separately using Python.
- The design is based on a fictional practice case and synthetic validation examples.
- No real client data or production systems were used.
- RTL verification covers five representative test cases; exhaustive testing of all possible input combinations was not performed.
- RTL simulation does not establish physical silicon functionality or timing performance.

### 11. Conclusion

The digital controller was implemented in synthesizable Verilog HDL and verified through Icarus Verilog simulation.

All five RTL test cases passed, and all three CSV validation cases passed.

A GTKWave waveform file was generated to inspect the digital signal transitions.

The project includes Verilog source code, a testbench, validation scripts, original and working datasets, documentation and evidence.

