`timescale 1ns/1ps
// tb_lab13.v - system test: the Lab 13 manual's 19-instruction program; expected values = Table 3.
module tb_lab13;
  `include "tb_common.vh"
  MIPS_SingleCycle #(.MEMFILE("lab13_table3.mem")) uut (.PC(), .Instr(), .ALUResult(), .WriteData(), .clk(clk), .rst(rst));
  initial begin
    $dumpfile("lab13.vcd"); $dumpvars(0, tb_lab13);
    $display("=== Lab 13 Table 3 program ===");
    run(200);
    $display("--- results (Lab 13 Table 3) ---");
    check_reg(8, 5);   check_reg(9, 10);  check_reg(10, 15); check_reg(11, 5);   // $t0-$t3
    check_reg(12, 0);  check_reg(13, 15); check_reg(14, 1);  check_reg(15, 15);  // $t4-$t7
    check_reg(16, 0);  check_reg(17, 7);  check_reg(18, -3); check_reg(19, 1);   // $s0-$s3
    check_mem(4, 15);  check_mem(8, -3);
    check_pc(32'h48);
    dump_state("lab13_table3.state");
    summary;
    $finish;
  end
endmodule
