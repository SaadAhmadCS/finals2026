`timescale 1ns/1ps
// Lab 13 Task 2: complete single-cycle MIPS = control unit + datapath
module MIPS_SingleCycle (
  output [31:0] PC, Instr, ALUResult, WriteData,
  input         clk, rst
);
  wire RegDst, ALUSrc, MemtoReg, RegWrite, MemRead, MemWrite, Branch, Jump, Zero;
  wire [1:0] ALUOp;
  ControlUnit cu (.RegDst(RegDst), .ALUSrc(ALUSrc), .MemtoReg(MemtoReg), .RegWrite(RegWrite),
                  .MemRead(MemRead), .MemWrite(MemWrite), .Branch(Branch), .Jump(Jump),
                  .ALUOp(ALUOp), .opcode(Instr[31:26]));
  Datapath dp (.PC(PC), .Instr(Instr), .ALUResult(ALUResult), .WriteData(WriteData), .Zero(Zero),
               .clk(clk), .rst(rst), .RegDst(RegDst), .ALUSrc(ALUSrc), .MemtoReg(MemtoReg),
               .RegWrite(RegWrite), .MemRead(MemRead), .MemWrite(MemWrite), .Branch(Branch),
               .Jump(Jump), .ALUOp(ALUOp));
endmodule
