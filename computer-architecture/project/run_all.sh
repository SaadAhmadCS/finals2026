#!/bin/sh
# run_all.sh - assemble the programs, run every test bench with Icarus Verilog,
# and compare the processor's final state with the Python golden model.
# Usage (from this folder): sh run_all.sh
set -e
cd "$(dirname "$0")"
mkdir -p sim
for p in demo lab13_table3 sum_1_to_10 factorial; do
  python3 tools/mips.py asm programs/$p.asm programs/$p.mem > /dev/null
  cp programs/$p.mem sim/
done
cd sim
fail=0
for t in tb_alu tb_control tb_memories tb_lab13 tb_sum tb_factorial tb_demo; do
  iverilog -g2005 -I ../tb -o $t.vvp ../rtl/*.v ../tb/$t.v
  vvp -n $t.vvp > $t.log
  if grep -q "ALL .* PASSED" $t.log && ! grep -q "FAIL" $t.log; then
    echo "PASS  $t  ($(grep -o 'ALL [0-9]* CHECKS PASSED' $t.log))"
  else
    echo "FAIL  $t  (see sim/$t.log)"; fail=1
  fi
done
for p in demo lab13_table3 sum_1_to_10 factorial; do
  python3 ../tools/mips.py state ../programs/$p.asm > $p.golden
  if diff -q $p.state $p.golden > /dev/null; then
    echo "PASS  golden model matches Verilog for $p (all 32 registers, PC, data memory)"
  else
    echo "FAIL  golden model differs for $p"; diff $p.state $p.golden; fail=1
  fi
done
exit $fail
