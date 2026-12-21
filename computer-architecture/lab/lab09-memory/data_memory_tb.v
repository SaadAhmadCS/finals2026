`timescale 1ns/1ps
module DataMemory_tb;
  reg         clk = 0, MemWrite, MemRead;
  reg  [31:0] Address, WriteData;
  wire [31:0] ReadData;
  DataMemory uut (.ReadData(ReadData), .Address(Address), .WriteData(WriteData),
                  .clk(clk), .MemWrite(MemWrite), .MemRead(MemRead));
  always #10 clk = ~clk;
  initial begin
    MemRead = 0; MemWrite = 1;
    Address = 32'h08; WriteData = 32'hDEADBEEF; @(negedge clk);
    Address = 32'h0C; WriteData = 32'h12345678; @(negedge clk);
    MemWrite = 0; MemRead = 1;
    Address = 32'h08; #1 $display("%s Mem[08] = %h", (ReadData==32'hDEADBEEF)?"PASS":"FAIL", ReadData);
    Address = 32'h0C; #1 $display("%s Mem[0C] = %h", (ReadData==32'h12345678)?"PASS":"FAIL", ReadData);
    MemRead = 0;      #1 $display("%s MemRead=0 gives %h", (ReadData==0)?"PASS":"FAIL", ReadData);
    // MemWrite = 0: nothing written
    MemRead = 1; Address = 32'h08; WriteData = 32'hFFFFFFFF; @(negedge clk);
    $display("%s no write when MemWrite=0: %h", (ReadData==32'hDEADBEEF)?"PASS":"FAIL", ReadData);
    $finish;
  end
endmodule
