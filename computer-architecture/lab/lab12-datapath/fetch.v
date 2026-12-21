`timescale 1ns/1ps
// Lab 12 Task 1: program counter, PC + 4 adder and instruction memory

module ProgramCounter (
  output reg [31:0] PC,
  input      [31:0] NextPC,
  input             clk, rst
);
  always @(posedge clk)
    if (rst) PC <= 32'd0;          // synchronous reset
    else     PC <= NextPC;
endmodule

module InstructionMemory (
  output [31:0] instr,
  input  [31:0] addr
);
  reg [31:0] mem [0:255];
  integer i;
  initial begin
    for (i = 0; i < 256; i = i + 1) mem[i] = 32'h0;
    $readmemh("program.mem", mem);
  end
  assign instr = mem[addr[9:2]];   // byte address -> word index
endmodule

// fetch unit used for Task 1: PC -> PC + 4 every cycle
module FetchUnit (
  output [31:0] PC, instr,
  input         clk, rst
);
  wire [31:0] PCPlus4 = PC + 32'd4;
  ProgramCounter    pcreg (.PC(PC), .NextPC(PCPlus4), .clk(clk), .rst(rst));
  InstructionMemory imem  (.instr(instr), .addr(PC));
endmodule
