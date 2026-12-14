module digital_controller (
    input wire reset,
    input wire enable,
    input wire input_a,
    input wire input_b,
    output wire expected_output
);

    assign expected_output =
        (~reset) & enable & input_a & input_b;

endmodule