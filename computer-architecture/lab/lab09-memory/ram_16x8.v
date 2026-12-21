`timescale 1ns/1ps
// Lab 9 Task 3: 16 x 8 RAM, synchronous write, asynchronous read
module RAM_16x8 (
  output [7:0] dout,
  input  [7:0] din,
  input  [3:0] addr,
  input        clk, we
);
  reg [7:0] mem [0:15];
  always @(posedge clk)
    if (we) mem[addr] <= din;   // write only at the rising edge
  assign dout = mem[addr];      // read follows the address immediately
endmodule
