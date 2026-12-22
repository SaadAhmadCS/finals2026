`timescale 1ns/1ps
// mips_cpu.v - top level: complete single-cycle MIPS processor = control unit + datapath.
// Instructions: add sub and or nor slt sll srl jr | addi andi ori slti lui lw sw beq bne | j jal
module MIPS_SingleCycle #(parameter MEMFILE = "program.mem") (
  output [31:0] PC, Instr, ALUResult, WriteData,
  input         clk, rst
);
  wire [1:0] RegDst, MemtoReg;
  wire [2:0] ALUOp;
  wire       ALUSrc, RegWrite, MemRead, MemWrite, Branch, BranchNE, Jump, JumpReg, ZeroExt, Zero;

  ControlUnit cu (.RegDst(RegDst), .MemtoReg(MemtoReg), .ALUSrc(ALUSrc), .RegWrite(RegWrite),
                  .MemRead(MemRead), .MemWrite(MemWrite), .Branch(Branch), .BranchNE(BranchNE),
                  .Jump(Jump), .JumpReg(JumpReg), .ZeroExt(ZeroExt), .ALUOp(ALUOp),
                  .Opcode(Instr[31:26]), .Funct(Instr[5:0]));

  Datapath #(MEMFILE) dp (.PC(PC), .Instr(Instr), .ALUResult(ALUResult), .WriteData(WriteData), .Zero(Zero),
               .clk(clk), .rst(rst), .RegDst(RegDst), .MemtoReg(MemtoReg), .ALUSrc(ALUSrc),
               .RegWrite(RegWrite), .MemRead(MemRead), .MemWrite(MemWrite), .Branch(Branch),
               .BranchNE(BranchNE), .Jump(Jump), .JumpReg(JumpReg), .ZeroExt(ZeroExt), .ALUOp(ALUOp));
endmodule
