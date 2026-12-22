#!/bin/sh
# Checks the "add xor and xori" lab answer in EXAM-GUIDE.md section 16:
# copies the project's RTL to a temp folder, applies the four changed lines, and runs a test program.
# Usage: sh test_xor_extension.sh   (needs Icarus Verilog)
set -e
here="$(cd "$(dirname "$0")" && pwd)"; proj="$here/../project"
t="$(mktemp -d)"; cp -r "$proj/rtl" "$proj/tb" "$t/"; cd "$t"
sed -i "s|      6'b001111: begin ALUSrc = 1; RegWrite = 1; ALUOp = 3'b110; end                  // lui|&\n      6'b001110: begin ALUSrc = 1; RegWrite = 1; ZeroExt = 1; ALUOp = 3'b111; end     // xori (NEW)|" rtl/control_unit.v
sed -i "s|                6'b101010: ALUControl = 4'b0111;    // slt|&\n                6'b100110: ALUControl = 4'b1101;    // xor (NEW)|; s|      3'b110: ALUControl = 4'b0101;                 // lui|&\n      3'b111: ALUControl = 4'b1101;                 // xori (NEW)|" rtl/alu_control.v
sed -i "s|      4'b1100: Result = ~(A \| B);|&\n      4'b1101: Result = A ^ B;                 // xor (NEW)|" rtl/alu.v
[ "$(grep -c NEW rtl/*.v | awk -F: '{s+=$2} END {print s}')" = 4 ] || { echo "FAIL: edits not applied"; exit 1; }
# addi $t0,$zero,0x0F0F / addi $t1,$zero,0xFF / xor $t2,$t0,$t1 / xori $t3,$t0,0xFFFF / halt
printf '20080F0F\n200900FF\n01095026\n390BFFFF\n1000FFFF\n' > xor.mem
cat > tb/tb_xor.v <<'TB'
`timescale 1ns/1ps
module tb_xor;
  `include "tb_common.vh"
  MIPS_SingleCycle #(.MEMFILE("xor.mem")) uut (.PC(), .Instr(), .ALUResult(), .WriteData(), .clk(clk), .rst(rst));
  initial begin
    run(20);
    check_reg(10, 32'h0FF0); check_reg(11, 32'hF0F0); check_pc(32'h10);
    summary; $finish;
  end
endmodule
TB
iverilog -g2005 -I tb -o x.vvp rtl/*.v tb/tb_xor.v
vvp -n x.vvp | grep -E "PASS|FAIL|CHECKS"
rm -rf "$t"
