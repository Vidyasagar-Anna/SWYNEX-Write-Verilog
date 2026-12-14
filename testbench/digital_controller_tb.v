
`timescale 1ns/1ps

module digital_controller_tb;

    reg reset;
    reg enable;
    reg input_a;
    reg input_b;

    wire expected_output;

    integer passed;
    integer failed;

    digital_controller dut (
        .reset(reset),
        .enable(enable),
        .input_a(input_a),
        .input_b(input_b),
        .expected_output(expected_output)
    );

    task check_case;
        input r, e, a, b;
        input expected;
        begin
            reset = r;
            enable = e;
            input_a = a;
            input_b = b;

            #10;

            if (expected_output === expected) begin
                $display("PASS: reset=%b enable=%b A=%b B=%b Y=%b",
                         r, e, a, b, expected_output);
                passed = passed + 1;
            end
            else begin
                $display("FAIL: reset=%b enable=%b A=%b B=%b Expected=%b Actual=%b",
                         r, e, a, b, expected, expected_output);
                failed = failed + 1;
            end
        end
    endtask

    initial begin

        $dumpfile("simulation/controller.vcd");
        $dumpvars(0, digital_controller_tb);

        passed = 0;
        failed = 0;

        $display("Digital Controller Simulation Started");

        check_case(0, 1, 1, 1, 1);
        check_case(1, 1, 1, 1, 0);
        check_case(0, 0, 1, 1, 0);
        check_case(0, 1, 0, 1, 0);
        check_case(0, 1, 1, 0, 0);

        $display("--------------------------------");
        $display("Total Passed: %0d", passed);
        $display("Total Failed: %0d", failed);
        $display("--------------------------------");

        if (failed == 0)
            $display("SIMULATION PASSED");
        else
            $display("SIMULATION FAILED");

        $finish;
    end

endmodule
