`timescale 1ns/1ps
module RegFile_4x8_struct_tb;
  reg        clk = 0, rst, RegWrite;
  reg  [1:0] ReadReg1, ReadReg2, WriteReg;
  reg  [7:0] WriteData;
  wire [7:0] ReadData1, ReadData2;
  RegFile_4x8_struct uut (.ReadData1(ReadData1), .ReadData2(ReadData2), .WriteData(WriteData),
      .ReadReg1(ReadReg1), .ReadReg2(ReadReg2), .WriteReg(WriteReg), .RegWrite(RegWrite),
      .clk(clk), .rst(rst));
  always #10 clk = ~clk;
  initial begin
    rst = 1; RegWrite = 0; WriteReg = 0; WriteData = 0; ReadReg1 = 0; ReadReg2 = 0;
    @(negedge clk) rst = 0;
    RegWrite = 1;
    WriteReg = 0; WriteData = 8'h11; @(negedge clk);
    WriteReg = 1; WriteData = 8'hAA; @(negedge clk);
    WriteReg = 2; WriteData = 8'h55; @(negedge clk);
    WriteReg = 3; WriteData = 8'hF0; @(negedge clk);
    RegWrite = 0; ReadReg1 = 1; ReadReg2 = 2; #1
    $display("R1=%h R2=%h (expect aa 55)", ReadData1, ReadData2);
    ReadReg1 = 0; ReadReg2 = 3; #1
    $display("R0=%h R3=%h (expect 11 f0)", ReadData1, ReadData2);
    WriteReg = 1; WriteData = 8'h77; @(negedge clk);   // RegWrite = 0 -> no write
    ReadReg1 = 1; #1
    $display("%s RegWrite=0 keeps R1=%h", (ReadData1==8'hAA)?"PASS":"FAIL", ReadData1);
    $finish;
  end
endmodule
