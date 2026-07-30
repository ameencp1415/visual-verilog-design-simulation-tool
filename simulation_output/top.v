module top(
    u1_A,
    u1_B,
    u2_B,
    u2_Y
);

input u1_A;
input u1_B;
input u2_B;

output u2_Y;

wire net_0;

NAND u1 (
    .A(u1_A),
    .B(u1_B),
    .Y(net_0)
);

NOR u2 (
    .A(net_0),
    .B(u2_B),
    .Y(u2_Y)
);

endmodule