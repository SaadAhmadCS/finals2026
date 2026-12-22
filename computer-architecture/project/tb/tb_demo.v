`timescale 1ns/1ps
// tb_demo.v - system test: runs programs/demo.mem (array sum, bubble sort, logic/shift tests)
// and checks every register and memory word the program changes (self-checking).
module tb_demo;
  `include "tb_common.vh"
  MIPS_SingleCycle #(.MEMFILE("demo.mem")) uut (.PC(), .Instr(), .ALUResult(), .WriteData(), .clk(clk), .rst(rst));
  initial begin
    $dumpfile("demo.vcd"); $dumpvars(0, tb_demo);
    $display("=== MIPS single-cycle processor: demo program ===");
    run(2000);
    $display("--- results ---");
    check_mem(0, -2);  check_mem(4, 1);  check_mem(8, 3);       // sorted array
    check_mem(12, 7);  check_mem(16, 10); check_mem(20, 15);
    check_mem(64, 34);                                           // sum
    check_mem(68, 17);                                           // max - min
    check_mem(72, 32'h12345678);                                 // lui + ori
    check_reg(2, 34);            check_reg(18, -2);  check_reg(19, 15);   // $v0 $s2 $s3
    check_reg(20, 17);           check_reg(9, 32'h12345678);              // $s4 $t1
    check_reg(10, 32'h78);       check_reg(11, 32'h780); check_reg(12, 32'h1234); // $t2 $t3 $t4
    check_reg(21, 32'h7F8);      check_reg(13, 32'hFFFFFFFF);             // $s5 $t5
    check_reg(22, 32'h12345678); check_reg(14, 1);  check_reg(15, 0);     // $s6 $t6 $t7
    check_reg(17, 6);            check_reg(31, 32'h44);                   // $s1 $ra
    check_reg(0, 0);
    check_pc(32'h80);
    dump_state("demo.state");
    summary;
    $finish;
  end
endmodule
