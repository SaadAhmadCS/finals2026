// testbench.sv - paste into the testbench pane of EDA Playground (top module: tb_lab13)
`timescale 1ns/1ps
// tb_lab13.v - system test: the Lab 13 manual's 19-instruction program; expected values = Table 3.
module tb_lab13;
  // ---- shared test bench code (from tb_common.vh) ----
// tb_common.vh - shared test bench code (clock, reset, run-until-halt, checks, trace with disassembly).
// Included inside each system test bench module. Needs: a CPU instance named "uut".

  reg clk = 0, rst = 1;
  integer errors = 0, checks = 0, cycles = 0;
  reg trace_on = 1;
  always #5 clk = ~clk;                       // 10 ns clock period

  // register names for printing
  function [8*5-1:0] rname(input [4:0] r);
    case (r)
      0: rname="$zero"; 1: rname="$at"; 2: rname="$v0"; 3: rname="$v1";
      4: rname="$a0"; 5: rname="$a1"; 6: rname="$a2"; 7: rname="$a3";
      8: rname="$t0"; 9: rname="$t1"; 10: rname="$t2"; 11: rname="$t3";
      12: rname="$t4"; 13: rname="$t5"; 14: rname="$t6"; 15: rname="$t7";
      16: rname="$s0"; 17: rname="$s1"; 18: rname="$s2"; 19: rname="$s3";
      20: rname="$s4"; 21: rname="$s5"; 22: rname="$s6"; 23: rname="$s7";
      24: rname="$t8"; 25: rname="$t9"; 26: rname="$k0"; 27: rname="$k1";
      28: rname="$gp"; 29: rname="$sp"; 30: rname="$fp"; default: rname="$ra";
    endcase
  endfunction

  // print one instruction in assembly form
  task disasm(input [31:0] i);
    reg [5:0] op, fn; reg [4:0] rs, rt, rd, sh; reg signed [15:0] imm;
    begin
      op = i[31:26]; rs = i[25:21]; rt = i[20:16]; rd = i[15:11]; sh = i[10:6]; fn = i[5:0]; imm = i[15:0];
      case (op)
        6'h00: case (fn)
                 6'h20: $write("add  %0s, %0s, %0s", rname(rd), rname(rs), rname(rt));
                 6'h22: $write("sub  %0s, %0s, %0s", rname(rd), rname(rs), rname(rt));
                 6'h24: $write("and  %0s, %0s, %0s", rname(rd), rname(rs), rname(rt));
                 6'h25: $write("or   %0s, %0s, %0s", rname(rd), rname(rs), rname(rt));
                 6'h27: $write("nor  %0s, %0s, %0s", rname(rd), rname(rs), rname(rt));
                 6'h2A: $write("slt  %0s, %0s, %0s", rname(rd), rname(rs), rname(rt));
                 6'h00: if (i == 0) $write("nop"); else $write("sll  %0s, %0s, %0d", rname(rd), rname(rt), sh);
                 6'h02: $write("srl  %0s, %0s, %0d", rname(rd), rname(rt), sh);
                 6'h08: $write("jr   %0s", rname(rs));
                 default: $write("??? R-type funct %h", fn);
               endcase
        6'h08: $write("addi %0s, %0s, %0d", rname(rt), rname(rs), imm);
        6'h0A: $write("slti %0s, %0s, %0d", rname(rt), rname(rs), imm);
        6'h0C: $write("andi %0s, %0s, 0x%h", rname(rt), rname(rs), i[15:0]);
        6'h0D: $write("ori  %0s, %0s, 0x%h", rname(rt), rname(rs), i[15:0]);
        6'h0F: $write("lui  %0s, 0x%h", rname(rt), i[15:0]);
        6'h23: $write("lw   %0s, %0d(%0s)", rname(rt), imm, rname(rs));
        6'h2B: $write("sw   %0s, %0d(%0s)", rname(rt), imm, rname(rs));
        6'h04: $write("beq  %0s, %0s, %0d", rname(rs), rname(rt), imm);
        6'h05: $write("bne  %0s, %0s, %0d", rname(rs), rname(rt), imm);
        6'h02: $write("j    0x%h", {4'b0, i[25:0], 2'b00});
        6'h03: $write("jal  0x%h", {4'b0, i[25:0], 2'b00});
        default: $write("??? opcode %h", op);
      endcase
    end
  endtask

  // reset, then run until the halt instruction (beq $zero,$zero,-1 = 1000FFFF) or max_cycles
  task run(input integer max_cycles);
    begin
      rst = 1; @(posedge clk); #1 rst = 0;
      $display("cycle  PC        instr     assembly                      | write-back");
      $display("-----  --------  --------  ----------------------------- | ----------");
      while (uut.Instr !== 32'h1000FFFF && cycles < max_cycles) begin
        if (trace_on) begin
          $write("%5d  %h  %h  ", cycles, uut.PC, uut.Instr);
          disasm(uut.Instr);
          if (uut.dp.RegWrite && uut.dp.WriteReg != 0)
            $write("\t| %0s <= %0d", rname(uut.dp.WriteReg), $signed(uut.WriteData));
          if (uut.dp.MemWrite)
            $write("\t| Mem[%0d] <= %0d", uut.ALUResult, $signed(uut.dp.ReadData2));
          if (uut.dp.PCSrc | uut.dp.Jump | uut.dp.JumpReg)
            $write("\t| PC -> %h", uut.dp.NextPC);
          $write("\n");
        end
        @(posedge clk); #1 cycles = cycles + 1;
      end
      if (uut.Instr === 32'h1000FFFF)
        $display("HALT reached at PC = 0x%h after %0d clock cycles (1 instruction per cycle)", uut.PC, cycles);
      else begin
        $display("ERROR: no halt after %0d cycles", cycles); errors = errors + 1;
      end
    end
  endtask

  task check_reg(input [4:0] r, input [31:0] expected);
    begin
      checks = checks + 1;
      if (uut.dp.rf.regs[r] === expected)
        $display("  PASS  %-5s = %0d (0x%h)", rname(r), $signed(expected), expected);
      else begin
        errors = errors + 1;
        $display("  FAIL  %-5s = %0d (0x%h), expected %0d (0x%h)", rname(r),
                 $signed(uut.dp.rf.regs[r]), uut.dp.rf.regs[r], $signed(expected), expected);
      end
    end
  endtask

  task check_mem(input [31:0] byte_addr, input [31:0] expected);
    begin
      checks = checks + 1;
      if (uut.dp.dmem.mem[byte_addr[9:2]] === expected)
        $display("  PASS  Mem[%0d] = %0d (0x%h)", byte_addr, $signed(expected), expected);
      else begin
        errors = errors + 1;
        $display("  FAIL  Mem[%0d] = %0d (0x%h), expected %0d (0x%h)", byte_addr,
                 $signed(uut.dp.dmem.mem[byte_addr[9:2]]), uut.dp.dmem.mem[byte_addr[9:2]],
                 $signed(expected), expected);
      end
    end
  endtask

  task check_pc(input [31:0] expected);
    begin
      checks = checks + 1;
      if (uut.PC === expected) $display("  PASS  PC = 0x%h", expected);
      else begin errors = errors + 1; $display("  FAIL  PC = 0x%h, expected 0x%h", uut.PC, expected); end
    end
  endtask

  // write every register and every non-zero memory word to a file (compared with the golden model)
  task dump_state(input [8*32-1:0] fname);
    integer fd, k;
    begin
      fd = $fopen(fname, "w");
      $fdisplay(fd, "PC %h", uut.PC);
      for (k = 0; k < 32; k = k + 1) $fdisplay(fd, "R%0d %h", k, uut.dp.rf.regs[k]);
      for (k = 0; k < 256; k = k + 1)
        if (uut.dp.dmem.mem[k] != 0) $fdisplay(fd, "M%0d %h", k*4, uut.dp.dmem.mem[k]);
      $fclose(fd);
    end
  endtask

  task summary;
    begin
      $display("==================================================");
      if (errors == 0) $display("ALL %0d CHECKS PASSED", checks);
      else             $display("%0d OF %0d CHECKS FAILED", errors, checks);
      $display("==================================================");
    end
  endtask
  // ---- end of shared code ----
  MIPS_SingleCycle #(.MEMFILE("program.mem")) uut (.PC(), .Instr(), .ALUResult(), .WriteData(), .clk(clk), .rst(rst));
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb_lab13);
    $display("=== Lab 13 Table 3 program ===");
    run(200);
    $display("--- results (Lab 13 Table 3) ---");
    check_reg(8, 5);   check_reg(9, 10);  check_reg(10, 15); check_reg(11, 5);   // $t0-$t3
    check_reg(12, 0);  check_reg(13, 15); check_reg(14, 1);  check_reg(15, 15);  // $t4-$t7
    check_reg(16, 0);  check_reg(17, 7);  check_reg(18, -3); check_reg(19, 1);   // $s0-$s3
    check_mem(4, 15);  check_mem(8, -3);
    check_pc(32'h48);
    summary;
    $finish;
  end
endmodule
