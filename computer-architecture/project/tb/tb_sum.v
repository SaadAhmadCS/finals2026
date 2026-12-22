`timescale 1ns/1ps
// tb_sum.v - system test: Lab 13 Task 4, sum of 1..10 stored at Mem[12].
module tb_sum;
  `include "tb_common.vh"
  MIPS_SingleCycle #(.MEMFILE("sum_1_to_10.mem")) uut (.PC(), .Instr(), .ALUResult(), .WriteData(), .clk(clk), .rst(rst));
  initial begin
    $dumpfile("sum.vcd"); $dumpvars(0, tb_sum);
    $display("=== Sum 1..10 ===");
    run(200);
    $display("--- results ---");
    check_mem(12, 55); check_reg(8, 55); check_reg(9, 11);
    check_pc(32'h20);
    dump_state("sum_1_to_10.state");
    summary;
    $finish;
  end
endmodule
