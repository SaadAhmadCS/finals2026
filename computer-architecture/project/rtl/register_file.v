`timescale 1ns/1ps
// register_file.v - 32 x 32-bit MIPS register file.
// Two asynchronous read ports (rs, rt), one synchronous write port (on posedge clk when RegWrite).
// Register $0 always reads as zero and writes to it are ignored.
module RegisterFile (
  output [31:0] ReadData1, ReadData2,
  input  [4:0]  ReadReg1, ReadReg2, WriteReg,
  input  [31:0] WriteData,
  input         RegWrite, clk, rst
);
  reg [31:0] regs [0:31];
  integer i;
  always @(posedge clk) begin
    if (rst)
      for (i = 0; i < 32; i = i + 1) regs[i] <= 32'd0;
    else if (RegWrite && WriteReg != 5'd0)
      regs[WriteReg] <= WriteData;
  end
  assign ReadData1 = (ReadReg1 == 5'd0) ? 32'd0 : regs[ReadReg1];
  assign ReadData2 = (ReadReg2 == 5'd0) ? 32'd0 : regs[ReadReg2];
endmodule
