module top;

wire net_0;

AND u1 (
    .A(),
    .B(),
    .Y(net_0)
);

OR u2 (
    .A(net_0),
    .B(),
    .Y()
);

endmodule