`timescale 1ns/1ps
module ROM_RF_Top_tb;
  reg         clk = 0, rst, RegWrite;
  reg  [5:0]  rom_addr;
  reg  [4:0]  WriteReg;
  reg  [31:0] WriteData;
  wire [31:0] instr, ReadData1, ReadData2;
  integer i;
  ROM_RF_Top uut (.instr(instr), .ReadData1(ReadData1), .ReadData2(ReadData2), .rom_addr(rom_addr),
                  .WriteReg(WriteReg), .WriteData(WriteData), .RegWrite(RegWrite), .clk(clk), .rst(rst));
  always #10 clk = ~clk;
  initial begin
    rst = 1; RegWrite = 0; WriteReg = 0; WriteData = 0; rom_addr = 0;
    @(negedge clk) rst = 0; RegWrite = 1;
    WriteReg = 8; WriteData = 5;  @(negedge clk);   // $t0 = 5
    WriteReg = 9; WriteData = 10; @(negedge clk);   // $t1 = 10
    RegWrite = 0;
    for (i = 0; i <= 8; i = i + 1) begin
      rom_addr = i; #1;
      $display("addr %0d instr=%h rs=%0d rt=%0d ReadData1=%0d ReadData2=%0d",
               i, instr, instr[25:21], instr[20:16], ReadData1, ReadData2);
      #19;
    end
    $finish;
  end
endmodule
