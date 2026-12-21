`timescale 1ns/1ps
// Practice: register file with WRITE-THROUGH (bypass): a register read in the same
// cycle it is written returns the NEW value at once (needed in a pipelined CPU,
// where write-back and decode happen in the same cycle).
module RegisterFile_WT (
  output [31:0] ReadData1, ReadData2,
  input  [31:0] WriteData,
  input  [4:0]  ReadReg1, ReadReg2, WriteReg,
  input         RegWrite, clk, rst
);
  reg [31:0] regs [0:31];
  integer i;
  always @(posedge clk)
    if (rst) for (i = 0; i < 32; i = i + 1) regs[i] <= 0;
    else if (RegWrite && WriteReg != 0) regs[WriteReg] <= WriteData;
  assign ReadData1 = (ReadReg1 == 0) ? 32'd0 :
                     (RegWrite && WriteReg == ReadReg1) ? WriteData : regs[ReadReg1];
  assign ReadData2 = (ReadReg2 == 0) ? 32'd0 :
                     (RegWrite && WriteReg == ReadReg2) ? WriteData : regs[ReadReg2];
endmodule
