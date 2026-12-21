`timescale 1ns/1ps
module RegisterFile_WT_tb;
  reg clk = 0, rst, RegWrite; reg [4:0] r1, r2, wr; reg [31:0] wd; wire [31:0] d1, d2;
  RegisterFile_WT uut (.ReadData1(d1), .ReadData2(d2), .WriteData(wd), .ReadReg1(r1), .ReadReg2(r2),
                       .WriteReg(wr), .RegWrite(RegWrite), .clk(clk), .rst(rst));
  always #10 clk = ~clk;
  initial begin
    rst = 1; RegWrite = 0; r1 = 0; r2 = 0; wr = 0; wd = 0; @(negedge clk) rst = 0;
    RegWrite = 1; wr = 4; wd = 32'h1234; r1 = 4; #1
    $display("%s same-cycle read gives new value %h", (d1==32'h1234)?"PASS":"FAIL", d1);
    $finish;
  end
endmodule
