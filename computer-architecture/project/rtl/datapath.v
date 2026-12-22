`timescale 1ns/1ps
// datapath.v - single-cycle MIPS datapath. Control signals come in from the control unit.
// Every instruction is fetched, decoded, executed, uses memory and writes back in ONE clock cycle.
module Datapath #(parameter MEMFILE = "program.mem") (
  output [31:0] PC, Instr, ALUResult, WriteData,
  output        Zero,
  input         clk, rst,
  input  [1:0]  RegDst, MemtoReg,
  input         ALUSrc, RegWrite, MemRead, MemWrite,
  input         Branch, BranchNE, Jump, JumpReg, ZeroExt,
  input  [2:0]  ALUOp
);
  wire [31:0] PCPlus4, BranchTarget, JumpTarget, PCBranch, PCJump, NextPC;
  wire [31:0] ReadData1, ReadData2, ExtImm, SrcB, MemReadData;
  wire [4:0]  WriteReg;
  wire [3:0]  ALUControl;
  wire        PCSrc;

  // ---------------- 1. instruction fetch ----------------
  ProgramCounter    pcreg (.PC(PC), .NextPC(NextPC), .clk(clk), .rst(rst));
  InstructionMemory #(MEMFILE) imem  (.Instr(Instr), .Addr(PC));
  assign PCPlus4 = PC + 32'd4;

  // ---------------- 2. decode and register read ----------------
  // write register: rt (I-type), rd (R-type) or 31 (jal)
  Mux3 #(5) regdst_mux (.Y(WriteReg), .D0(Instr[20:16]), .D1(Instr[15:11]), .D2(5'd31), .S(RegDst));
  RegisterFile rf (.ReadData1(ReadData1), .ReadData2(ReadData2),
                   .ReadReg1(Instr[25:21]), .ReadReg2(Instr[20:16]), .WriteReg(WriteReg),
                   .WriteData(WriteData), .RegWrite(RegWrite), .clk(clk), .rst(rst));
  SignExtend ext (.Out(ExtImm), .In(Instr[15:0]), .ZeroExt(ZeroExt));

  // ---------------- 3. execute ----------------
  Mux2 #(32) alusrc_mux (.Y(SrcB), .D0(ReadData2), .D1(ExtImm), .S(ALUSrc));
  ALUControlUnit aluctl (.ALUControl(ALUControl), .ALUOp(ALUOp), .Funct(Instr[5:0]));
  ALU alu (.Result(ALUResult), .Zero(Zero), .A(ReadData1), .B(SrcB),
           .Shamt(Instr[10:6]), .ALUControl(ALUControl));

  // ---------------- 4. memory access ----------------
  DataMemory dmem (.ReadData(MemReadData), .Address(ALUResult), .WriteData(ReadData2),
                   .MemWrite(MemWrite), .MemRead(MemRead), .clk(clk));

  // ---------------- 5. write back ----------------
  // ALU result (R-type, I-type), memory data (lw) or return address PC+4 (jal)
  Mux3 #(32) memtoreg_mux (.Y(WriteData), .D0(ALUResult), .D1(MemReadData), .D2(PCPlus4), .S(MemtoReg));

  // ---------------- next PC: PC+4, branch, jump, jump register ----------------
  assign BranchTarget = PCPlus4 + {ExtImm[29:0], 2'b00};             // PC + 4 + (offset << 2)
  assign PCSrc        = (Branch & Zero) | (BranchNE & ~Zero);         // beq taken / bne taken
  assign JumpTarget   = {PCPlus4[31:28], Instr[25:0], 2'b00};         // pseudo-direct address
  Mux2 #(32) branch_mux (.Y(PCBranch), .D0(PCPlus4),  .D1(BranchTarget), .S(PCSrc));
  Mux2 #(32) jump_mux   (.Y(PCJump),   .D0(PCBranch), .D1(JumpTarget),   .S(Jump));
  Mux2 #(32) jr_mux     (.Y(NextPC),   .D0(PCJump),   .D1(ReadData1),    .S(JumpReg));
endmodule
