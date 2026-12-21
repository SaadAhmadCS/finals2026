`timescale 1ns/1ps
// Lab 11 Task 4: register file + ALU + ALU control + sign extend + 2 muxes
// Executes R-type and addi; the ALU result is written back.
module ExecuteUnit (
  output [31:0] ALUResult,
  output        Zero,
  input  [31:0] instr,
  input         clk, rst, RegWrite, RegDst, ALUSrc,
  input  [1:0]  ALUOp
);
  wire [31:0] rd1, rd2, signimm, srcB;
  wire [4:0]  writereg;
  wire [3:0]  aluctl;

  assign writereg = RegDst ? instr[15:11] : instr[20:16];   // rd : rt
  assign srcB     = ALUSrc ? signimm      : rd2;            // imm : register

  RegisterFile   rf (.ReadData1(rd1), .ReadData2(rd2), .WriteData(ALUResult),
                     .ReadReg1(instr[25:21]), .ReadReg2(instr[20:16]), .WriteReg(writereg),
                     .RegWrite(RegWrite), .clk(clk), .rst(rst));
  SignExtend     se (.out(signimm), .in(instr[15:0]));
  ALUControlUnit ac (.ALUControl(aluctl), .ALUOp(ALUOp), .funct(instr[5:0]));
  ALU            alu(.Result(ALUResult), .Zero(Zero), .A(rd1), .B(srcB), .ALUControl(aluctl));
endmodule
