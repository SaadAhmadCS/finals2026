`timescale 1ns/1ps
// Lab 13 Task 4: sum 1..10 with a loop, store 55 at byte address 12.
// Run with:  cp sum_program.mem program.mem  (or change the file name in InstructionMemory)
module Sum_tb;
  reg clk = 0, rst;
  wire [31:0] PC, Instr, ALUResult, WriteData;
  integer cycles = 0;
  MIPS_SingleCycle uut (.PC(PC), .Instr(Instr), .ALUResult(ALUResult), .WriteData(WriteData),
                        .clk(clk), .rst(rst));
  always #10 clk = ~clk;
  initial begin
    rst = 1; @(negedge clk) rst = 0;
    while (PC != 32'h20) begin @(negedge clk); cycles = cycles + 1; end   // until the halt instruction
    $display("Reached halt after %0d cycles; Mem[12] = %0d  $t0 = %0d", cycles,
             uut.dp.dmem.mem[3], uut.dp.rf.regs[8]);
    $display("%s", (uut.dp.dmem.mem[3] == 55) ? "PASS sum = 55" : "FAIL");
    $finish;
  end
endmodule
