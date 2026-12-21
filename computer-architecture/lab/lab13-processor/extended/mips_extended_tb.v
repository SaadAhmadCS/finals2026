`timescale 1ns/1ps
module MIPS_Extended_tb;
  reg clk = 0, rst;
  wire [31:0] PC, Instr, ALUResult, WriteData;
  integer errors = 0;
  MIPS_Extended uut (.PC(PC), .Instr(Instr), .ALUResult(ALUResult), .WriteData(WriteData), .clk(clk), .rst(rst));
  always #10 clk = ~clk;
  task check(input [31:0] got, input [31:0] exp, input [8*14-1:0] name);
    begin
      $display("%s %0s = %h", (got===exp)?"PASS":"FAIL", name, got);
      if (got !== exp) errors = errors + 1;
    end
  endtask
  initial begin
    rst = 1; @(negedge clk) rst = 0;
    repeat (12) begin #1 $display("PC=%h Instr=%h ALUResult=%h", PC, Instr, ALUResult); @(negedge clk); end
    check(uut.rf.regs[8],  32'd5,        "$t0 addi");
    check(uut.rf.regs[9],  32'h0000F0F0, "$t1 ori");
    check(uut.rf.regs[10], 32'h000000F0, "$t2 andi");
    check(uut.rf.regs[11], 32'hFFFFFFFA, "$t3 nor");
    check(uut.rf.regs[12], 32'd40,       "$t4 sll");
    check(uut.rf.regs[16], 32'd0,        "$s0 bne taken");
    check(uut.rf.regs[17], 32'd7,        "$s1 bne not");
    check(PC,              32'h24,       "PC");
    $display("Total errors = %0d", errors);
    $finish;
  end
endmodule
