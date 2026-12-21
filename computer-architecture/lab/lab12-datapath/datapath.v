`timescale 1ns/1ps
// Lab 12 Tasks 3-4 (+ Lab 13 Task 2 jump): single-cycle MIPS datapath.
// Control signals are inputs. Needs: RegisterFile, ALU, ALUControlUnit, SignExtend,
// ProgramCounter, InstructionMemory, DataMemory.
module Datapath (
  output [31:0] PC, Instr, ALUResult, WriteData,
  output        Zero,
  input         clk, rst,
  input         RegDst, ALUSrc, MemtoReg, RegWrite, MemRead, MemWrite, Branch, Jump,
  input  [1:0]  ALUOp
);
  wire [31:0] PCPlus4, BranchTarget, JumpTarget, PCAfterBranch, NextPC;
  wire [31:0] ReadData1, ReadData2, SignImm, SrcB, MemReadData;
  wire [4:0]  WriteReg;
  wire [3:0]  ALUControl;
  wire        PCSrc;

  // ---------- fetch ----------
  ProgramCounter    pcreg (.PC(PC), .NextPC(NextPC), .clk(clk), .rst(rst));
  InstructionMemory imem  (.instr(Instr), .addr(PC));
  assign PCPlus4 = PC + 32'd4;

  // ---------- decode / register read ----------
  assign WriteReg = RegDst ? Instr[15:11] : Instr[20:16];          // rd : rt
  RegisterFile rf (.ReadData1(ReadData1), .ReadData2(ReadData2), .WriteData(WriteData),
                   .ReadReg1(Instr[25:21]), .ReadReg2(Instr[20:16]), .WriteReg(WriteReg),
                   .RegWrite(RegWrite), .clk(clk), .rst(rst));
  SignExtend se (.out(SignImm), .in(Instr[15:0]));

  // ---------- execute ----------
  assign SrcB = ALUSrc ? SignImm : ReadData2;
  ALUControlUnit ac  (.ALUControl(ALUControl), .ALUOp(ALUOp), .funct(Instr[5:0]));
  ALU            alu (.Result(ALUResult), .Zero(Zero), .A(ReadData1), .B(SrcB), .ALUControl(ALUControl));

  // ---------- memory ----------
  DataMemory dmem (.ReadData(MemReadData), .Address(ALUResult), .WriteData(ReadData2),
                   .clk(clk), .MemWrite(MemWrite), .MemRead(MemRead));

  // ---------- write back ----------
  assign WriteData = MemtoReg ? MemReadData : ALUResult;   // data written to the register file

  // ---------- next PC (branch + jump) ----------
  assign BranchTarget  = PCPlus4 + (SignImm << 2);
  assign PCSrc         = Branch & Zero;
  assign PCAfterBranch = PCSrc ? BranchTarget : PCPlus4;
  assign JumpTarget    = {PCPlus4[31:28], Instr[25:0], 2'b00};
  assign NextPC        = Jump ? JumpTarget : PCAfterBranch;
endmodule
