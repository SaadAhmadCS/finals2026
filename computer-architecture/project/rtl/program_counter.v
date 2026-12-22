`timescale 1ns/1ps
// program_counter.v - 32-bit program counter (PC) register.
// Loads NextPC on every rising clock edge; synchronous active-high reset sets PC = 0.
module ProgramCounter (
  output reg [31:0] PC,
  input      [31:0] NextPC,
  input             clk, rst
);
  always @(posedge clk)
    if (rst) PC <= 32'd0;
    else     PC <= NextPC;
endmodule
