`timescale 1ns/1ps
// tb_factorial.v - system test: 5! = 120 with a shift-and-add multiply subroutine (jal / jr).
module tb_factorial;
  `include "tb_common.vh"
  MIPS_SingleCycle #(.MEMFILE("factorial.mem")) uut (.PC(), .Instr(), .ALUResult(), .WriteData(), .clk(clk), .rst(rst));
  initial begin
    $dumpfile("factorial.vcd"); $dumpvars(0, tb_factorial);
    $display("=== Factorial 5! ===");
    trace_on = 0;                      // 127 instructions: print only the results
    run(1000);
    $display("--- results ---");
    check_mem(0, 120); check_reg(17, 120); check_reg(16, 0);
    check_pc(32'h28);
    dump_state("factorial.state");
    summary;
    $finish;
  end
endmodule
