#!/bin/sh
# Compile and run every lab test bench with Icarus Verilog:  sh run_all.sh
set -e
cd "$(dirname "$0")"
run() { dir=$1; shift; echo "===== $dir: $*"; (cd "$dir" && iverilog -g2005 -o /tmp/ca_sim "$@" && vvp -n /tmp/ca_sim | grep -v -e "Not enough words" -e VCD); }
run lab01-08-basics     basics.v basics_tb.v
run lab09-memory        rom_16x8.v rom_16x8_tb.v
run lab09-memory        rom_64x32.v rom_64x32_tb.v
run lab09-memory        ram_16x8.v ram_16x8_tb.v
run lab09-memory        data_memory.v data_memory_tb.v
run lab10-register-file regfile_4x8_structural.v regfile_4x8_structural_tb.v
run lab10-register-file register_file.v register_file_tb.v
run lab10-register-file rom_64x32.v register_file.v rom_regfile_top.v rom_regfile_top_tb.v
run lab10-register-file register_file_writethrough.v register_file_writethrough_tb.v
run lab11-alu-execute   alu.v alu_control.v sign_extend.v alu_tb.v
run lab11-alu-execute   register_file.v alu.v alu_control.v sign_extend.v execute_unit.v execute_unit_tb.v
run lab12-datapath      fetch.v fetch_tb.v
run lab12-datapath      fetch.v ../lab09-memory/data_memory.v ../lab11-alu-execute/register_file.v ../lab11-alu-execute/alu.v ../lab11-alu-execute/alu_control.v ../lab11-alu-execute/sign_extend.v datapath.v datapath_tb.v
run lab13-processor     control_unit.v control_unit_tb.v
run lab13-processor     mips_all_in_one.v mips_tb.v
for p in sum multiply; do
  echo "===== lab13-processor: ${p}_program.mem"
  t=$(mktemp -d); cp lab13-processor/${p}_program.mem $t/program.mem
  iverilog -g2005 -o $t/sim lab13-processor/mips_all_in_one.v lab13-processor/${p}_tb.v && (cd $t && vvp -n sim | grep -v "Not enough words")
done
run lab13-processor/extended ../../lab11-alu-execute/register_file.v ../../lab09-memory/data_memory.v ../../lab12-datapath/fetch.v mips_extended.v mips_extended_tb.v
