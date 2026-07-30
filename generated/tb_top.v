`timescale 1ns/1ps

module tb;

reg u1_A;
reg u1_B;
reg u2_B;

wire u2_Y;

top dut (
    .u1_A(u1_A),
    .u1_B(u1_B),
    .u2_B(u2_B),
    .u2_Y(u2_Y)
);

initial begin
    u1_A = 0;
    u1_B = 0;
    u2_B = 0;

    #10;
    u1_A = 1;
    #10;
    u1_B = 1;
    #10;
    u2_B = 1;
    #10;

    #20;
    $finish;
end

initial begin
    $dumpfile("wave.vcd");
    $dumpvars(0, dut);
end

endmodule