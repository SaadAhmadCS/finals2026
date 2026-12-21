`timescale 1ns/1ps
// Lab 10 Task 4: instruction ROM (Lab 9) + register file
module ROM_RF_Top (
  output [31:0] instr, ReadData1, ReadData2,
  input  [5:0]  rom_addr,
  input  [4:0]  WriteReg,
  input  [31:0] WriteData,
  input         RegWrite, clk, rst
);
  ROM_64x32 rom (.data(instr), .addr(rom_addr));
  RegisterFile rf (.ReadData1(ReadData1), .ReadData2(ReadData2), .WriteData(WriteData),
                   .ReadReg1(instr[25:21]), .ReadReg2(instr[20:16]), .WriteReg(WriteReg),
                   .RegWrite(RegWrite), .clk(clk), .rst(rst));
endmodule
