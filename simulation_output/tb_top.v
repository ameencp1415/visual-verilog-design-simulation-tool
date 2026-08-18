`timescale 1ns/1ps

module tb;

reg u4_A;
reg u4_B;
reg u5_B;

wire u5_Y;

top dut (
    .u4_A(u4_A),
    .u4_B(u4_B),
    .u5_B(u5_B),
    .u5_Y(u5_Y)
);

initial begin
    u4_A = 0;
    u4_B = 0;
    u5_B = 0;

    #10;
    u4_A = 1;
    #10;
    u4_B = 1;
    #10;
    u5_B = 1;
    #10;

    #20;
    $finish;
end

initial begin
    $dumpfile("wave.vcd");
    $dumpvars(0, dut);
end

endmodule