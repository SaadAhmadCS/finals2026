`timescale 1ns/1ps
// Lab 9 Task 4 / Lab 12 Task 2: 256 x 32 data memory, byte address, word selected by Address[9:2]
module DataMemory (
  output [31:0] ReadData,
  input  [31:0] Address, WriteData,
  input         clk, MemWrite, MemRead
);
  reg [31:0] mem [0:255];
  integer i;
  initial for (i = 0; i < 256; i = i + 1) mem[i] = 32'h0;   // simulation start value
  always @(posedge clk)
    if (MemWrite) mem[Address[9:2]] <= WriteData;           // synchronous write
  assign ReadData = MemRead ? mem[Address[9:2]] : 32'h0;    // asynchronous read
endmodule
