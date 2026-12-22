`timescale 1ns/1ps
// data_memory.v - 256 x 32-bit data RAM (1 KB).
// Byte address, word index = Address[9:2]. Write is synchronous (posedge clk when MemWrite);
// read is asynchronous and enabled by MemRead (gives 0 otherwise).
module DataMemory (
  output [31:0] ReadData,
  input  [31:0] Address, WriteData,
  input         MemWrite, MemRead, clk
);
  reg [31:0] mem [0:255];
  integer i;
  initial for (i = 0; i < 256; i = i + 1) mem[i] = 32'd0;
  always @(posedge clk)
    if (MemWrite) mem[Address[9:2]] <= WriteData;
  assign ReadData = MemRead ? mem[Address[9:2]] : 32'd0;
endmodule
