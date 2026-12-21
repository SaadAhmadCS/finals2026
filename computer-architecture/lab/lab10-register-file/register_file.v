`timescale 1ns/1ps
// Lab 10 Task 2: 32 x 32 MIPS register file (behavioral)
// Rules: 2 asynchronous reads, 1 synchronous write, $0 always zero,
//        active-high synchronous reset clears all registers.
module RegisterFile (
  output [31:0] ReadData1, ReadData2,
  input  [31:0] WriteData,
  input  [4:0]  ReadReg1, ReadReg2, WriteReg,
  input         RegWrite, clk, rst
);
  reg [31:0] regs [0:31];
  integer i;
  always @(posedge clk) begin
    if (rst)
      for (i = 0; i < 32; i = i + 1) regs[i] <= 32'b0;
    else if (RegWrite && WriteReg != 5'd0)      // writes to $0 are ignored
      regs[WriteReg] <= WriteData;
  end
  assign ReadData1 = (ReadReg1 == 5'd0) ? 32'b0 : regs[ReadReg1];
  assign ReadData2 = (ReadReg2 == 5'd0) ? 32'b0 : regs[ReadReg2];
endmodule
