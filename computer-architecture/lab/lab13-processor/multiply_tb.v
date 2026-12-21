`timescale 1ns/1ps
// Practice program: 6 x 7 by repeated addition, result stored at byte address 16
module Multiply_tb;
  reg clk = 0, rst; wire [31:0] PC, Instr, ALUResult, WriteData; integer cycles = 0;
  MIPS_SingleCycle uut (.PC(PC), .Instr(Instr), .ALUResult(ALUResult), .WriteData(WriteData), .clk(clk), .rst(rst));
  always #10 clk = ~clk;
  initial begin
    rst = 1; @(negedge clk) rst = 0;
    while (PC != 32'h20) begin @(negedge clk); cycles = cycles + 1; end
    $display("%s Mem[16] = %0d after %0d cycles", (uut.dp.dmem.mem[4]==42)?"PASS":"FAIL", uut.dp.dmem.mem[4], cycles);
    $finish;
  end
endmodule
