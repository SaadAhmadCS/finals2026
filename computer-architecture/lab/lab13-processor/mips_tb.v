`timescale 1ns/1ps
// Lab 13 Task 3: run the whole program, check Table 3 (PASS/FAIL)
module MIPS_tb;
  reg clk = 0, rst;
  wire [31:0] PC, Instr, ALUResult, WriteData;
  integer errors = 0;
  MIPS_SingleCycle uut (.PC(PC), .Instr(Instr), .ALUResult(ALUResult), .WriteData(WriteData),
                        .clk(clk), .rst(rst));
  always #10 clk = ~clk;

  task check(input [31:0] got, input [31:0] exp, input [8*8-1:0] name);
    begin
      if (got === exp) $display("PASS %0s = %0d", name, $signed(got));
      else begin $display("FAIL %0s = %0d (expected %0d)", name, $signed(got), $signed(exp)); errors = errors + 1; end
    end
  endtask

  initial begin
    $dumpfile("mips.vcd"); $dumpvars(0, MIPS_tb);
    rst = 1; @(negedge clk) rst = 0;
    repeat (30) begin
      #1 $display("PC=%h Instr=%h ALUResult=%h WriteData=%h", PC, Instr, ALUResult, WriteData);
      @(negedge clk);
    end
    check(uut.dp.rf.regs[8],  5,  "$t0");  check(uut.dp.rf.regs[9],  10, "$t1");
    check(uut.dp.rf.regs[10], 15, "$t2");  check(uut.dp.rf.regs[11], 5,  "$t3");
    check(uut.dp.rf.regs[12], 0,  "$t4");  check(uut.dp.rf.regs[13], 15, "$t5");
    check(uut.dp.rf.regs[14], 1,  "$t6");  check(uut.dp.rf.regs[15], 15, "$t7");
    check(uut.dp.rf.regs[16], 0,  "$s0");  check(uut.dp.rf.regs[17], 7,  "$s1");
    check(uut.dp.rf.regs[18], -3, "$s2");  check(uut.dp.rf.regs[19], 1,  "$s3");
    check(uut.dp.dmem.mem[1], 15, "Mem[4]"); check(uut.dp.dmem.mem[2], -3, "Mem[8]");
    check(PC, 32'h48, "PC");
    $display("Total errors = %0d", errors);
    $finish;
  end
endmodule
