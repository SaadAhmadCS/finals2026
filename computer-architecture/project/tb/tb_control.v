`timescale 1ns/1ps
// tb_control.v - unit test: main control unit + ALU control for every instruction (the control table).
module tb_control;
  reg [5:0] Op, Fn;
  wire [1:0] RegDst, MemtoReg; wire [2:0] ALUOp; wire [3:0] ALUCtl;
  wire ALUSrc, RegWrite, MemRead, MemWrite, Branch, BranchNE, Jump, JumpReg, ZeroExt;
  integer errors = 0, checks = 0;
  ControlUnit cu (.RegDst(RegDst), .MemtoReg(MemtoReg), .ALUSrc(ALUSrc), .RegWrite(RegWrite),
                  .MemRead(MemRead), .MemWrite(MemWrite), .Branch(Branch), .BranchNE(BranchNE),
                  .Jump(Jump), .JumpReg(JumpReg), .ZeroExt(ZeroExt), .ALUOp(ALUOp), .Opcode(Op), .Funct(Fn));
  ALUControlUnit ac (.ALUControl(ALUCtl), .ALUOp(ALUOp), .Funct(Fn));
  // expected = {RegDst, ALUSrc, MemtoReg, RegWrite, MemRead, MemWrite, Branch, BranchNE, Jump, JumpReg, ZeroExt, ALUCtl}
  task t(input [8*4-1:0] name, input [5:0] op, input [5:0] fn, input [17:0] exp);
    reg [17:0] got;
    begin
      Op = op; Fn = fn; #1;
      got = {RegDst, ALUSrc, MemtoReg, RegWrite, MemRead, MemWrite, Branch, BranchNE, Jump, JumpReg, ZeroExt, ALUCtl};
      checks = checks + 1;
      if (got !== exp) begin errors = errors + 1; $display("  FAIL %-4s got %b expected %b", name, got, exp); end
      else $display("  PASS %-4s RegDst=%b ALUSrc=%b MemtoReg=%b RegWrite=%b MemRead=%b MemWrite=%b Branch=%b BranchNE=%b Jump=%b JumpReg=%b ZeroExt=%b ALUctl=%b",
                    name, RegDst, ALUSrc, MemtoReg, RegWrite, MemRead, MemWrite, Branch, BranchNE, Jump, JumpReg, ZeroExt, ALUCtl);
    end
  endtask
  initial begin
    $display("=== Control unit + ALU control unit test ===");
    //                         RD ALUSrc MtR RW MR MW Br Bne J  JR ZE  ALUctl
    t("add",  6'h00, 6'h20, {2'b01,1'b0,2'b00,1'b1,1'b0,1'b0,1'b0,1'b0,1'b0,1'b0,1'b0,4'b0010});
    t("sub",  6'h00, 6'h22, {2'b01,1'b0,2'b00,1'b1,1'b0,1'b0,1'b0,1'b0,1'b0,1'b0,1'b0,4'b0110});
    t("and",  6'h00, 6'h24, {2'b01,1'b0,2'b00,1'b1,1'b0,1'b0,1'b0,1'b0,1'b0,1'b0,1'b0,4'b0000});
    t("or",   6'h00, 6'h25, {2'b01,1'b0,2'b00,1'b1,1'b0,1'b0,1'b0,1'b0,1'b0,1'b0,1'b0,4'b0001});
    t("nor",  6'h00, 6'h27, {2'b01,1'b0,2'b00,1'b1,1'b0,1'b0,1'b0,1'b0,1'b0,1'b0,1'b0,4'b1100});
    t("slt",  6'h00, 6'h2A, {2'b01,1'b0,2'b00,1'b1,1'b0,1'b0,1'b0,1'b0,1'b0,1'b0,1'b0,4'b0111});
    t("sll",  6'h00, 6'h00, {2'b01,1'b0,2'b00,1'b1,1'b0,1'b0,1'b0,1'b0,1'b0,1'b0,1'b0,4'b0011});
    t("srl",  6'h00, 6'h02, {2'b01,1'b0,2'b00,1'b1,1'b0,1'b0,1'b0,1'b0,1'b0,1'b0,1'b0,4'b0100});
    t("jr",   6'h00, 6'h08, {2'b00,1'b0,2'b00,1'b0,1'b0,1'b0,1'b0,1'b0,1'b0,1'b1,1'b0,4'b0010});
    t("lw",   6'h23, 6'h00, {2'b00,1'b1,2'b01,1'b1,1'b1,1'b0,1'b0,1'b0,1'b0,1'b0,1'b0,4'b0010});
    t("sw",   6'h2B, 6'h00, {2'b00,1'b1,2'b00,1'b0,1'b0,1'b1,1'b0,1'b0,1'b0,1'b0,1'b0,4'b0010});
    t("beq",  6'h04, 6'h00, {2'b00,1'b0,2'b00,1'b0,1'b0,1'b0,1'b1,1'b0,1'b0,1'b0,1'b0,4'b0110});
    t("bne",  6'h05, 6'h00, {2'b00,1'b0,2'b00,1'b0,1'b0,1'b0,1'b0,1'b1,1'b0,1'b0,1'b0,4'b0110});
    t("addi", 6'h08, 6'h00, {2'b00,1'b1,2'b00,1'b1,1'b0,1'b0,1'b0,1'b0,1'b0,1'b0,1'b0,4'b0010});
    t("slti", 6'h0A, 6'h00, {2'b00,1'b1,2'b00,1'b1,1'b0,1'b0,1'b0,1'b0,1'b0,1'b0,1'b0,4'b0111});
    t("andi", 6'h0C, 6'h00, {2'b00,1'b1,2'b00,1'b1,1'b0,1'b0,1'b0,1'b0,1'b0,1'b0,1'b1,4'b0000});
    t("ori",  6'h0D, 6'h00, {2'b00,1'b1,2'b00,1'b1,1'b0,1'b0,1'b0,1'b0,1'b0,1'b0,1'b1,4'b0001});
    t("lui",  6'h0F, 6'h00, {2'b00,1'b1,2'b00,1'b1,1'b0,1'b0,1'b0,1'b0,1'b0,1'b0,1'b0,4'b0101});
    t("j",    6'h02, 6'h00, {2'b00,1'b0,2'b00,1'b0,1'b0,1'b0,1'b0,1'b0,1'b1,1'b0,1'b0,4'b0010});
    t("jal",  6'h03, 6'h00, {2'b10,1'b0,2'b10,1'b1,1'b0,1'b0,1'b0,1'b0,1'b1,1'b0,1'b0,4'b0010});
    t("bad",  6'h3F, 6'h00, {2'b00,1'b0,2'b00,1'b0,1'b0,1'b0,1'b0,1'b0,1'b0,1'b0,1'b0,4'b0010}); // unknown: no writes
    if (errors == 0) $display("CONTROL: ALL %0d CHECKS PASSED", checks);
    else $display("CONTROL: %0d OF %0d CHECKS FAILED", errors, checks);
    $finish;
  end
endmodule
