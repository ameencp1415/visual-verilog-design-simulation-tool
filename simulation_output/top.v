module top(
    u4_A,
    u4_B,
    u5_B,
    u5_Y
);

input u4_A;
input u4_B;
input u5_B;

output u5_Y;

wire net_0;

NOR u4 (
    .A(u4_A),
    .B(u4_B),
    .Y(net_0)
);

NAND u5 (
    .A(net_0),
    .B(u5_B),
    .Y(u5_Y)
);

endmodule