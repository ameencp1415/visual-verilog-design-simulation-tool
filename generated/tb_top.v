`timescale 1ns/1ps

module tb;

top dut();

initial begin

    // TODO: Apply stimulus

    #100;
    $finish;

end

initial begin
    $dumpfile("wave.vcd");
    $dumpvars(0, dut);
end

endmodule