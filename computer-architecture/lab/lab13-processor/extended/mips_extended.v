`timescale 1ns/1ps
// PRACTICE EXTENSION (likely lab-final twist): add bne, andi, ori, nor, sll
// to the Lab 13 processor. Changes from the base design are marked  // NEW
// Base modules reused unchanged: RegisterFile, DataMemory, ProgramCounter, InstructionMemory.

module ALU_ext (
  output reg [31:0] Result,
  output            Zero,
  input      [31:0] A, B,
  input      [4:0]  shamt,                          // NEW (for sll)
  input      [3:0]  ALUControl
);
  always @(*)
    case (ALUControl)
      4'b0000: Result = A & B;
      4'b0001: Result = A | B;
      4'b0010: Result = A + B;
      4'b0110: Result = A - B;
      4'b0111: Result = ($signed(A) < $signed(B)) ? 32'd1 : 32'd0;
      4'b1100: Result = ~(A | B);                   // NEW nor
      4'b0011: Result = B << shamt;                 // NEW sll (shifts rt)
      default: Result = 32'd0;
    endcase
  assign Zero = (Result == 32'd0);
endmodule

// ALUOp widened to 3 bits because andi/ori need their own ALU operation    // NEW
module ALUControl_ext (output reg [3:0] ALUControl, input [2:0] ALUOp, input [5:0] funct);
  always @(*)
    case (ALUOp)
      3'b000: ALUControl = 4'b0010;                 // lw, sw, addi
      3'b001: ALUControl = 4'b0110;                 // beq, bne
      3'b011: ALUControl = 4'b0000;                 // andi   NEW
      3'b100: ALUControl = 4'b0001;                 // ori    NEW
      3'b010: case (funct)
                6'b100000: ALUControl = 4'b0010;    // add
                6'b100010: ALUControl = 4'b0110;    // sub
                6'b100100: ALUControl = 4'b0000;    // and
                6'b100101: ALUControl = 4'b0001;    // or
                6'b101010: ALUControl = 4'b0111;    // slt
                6'b100111: ALUControl = 4'b1100;    // nor  NEW
                6'b000000: ALUControl = 4'b0011;    // sll  NEW
                default:   ALUControl = 4'b0000;
              endcase
      default: ALUControl = 4'b0000;
    endcase
endmodule

module ControlUnit_ext (
  output reg       RegDst, ALUSrc, MemtoReg, RegWrite, MemRead, MemWrite,
  output reg       Branch, BranchNE, Jump, ZeroExt,  // NEW: BranchNE, ZeroExt
  output reg [2:0] ALUOp,
  input      [5:0] opcode
);
  always @(*) begin
    {RegDst, ALUSrc, MemtoReg, RegWrite, MemRead, MemWrite, Branch, BranchNE, Jump, ZeroExt} = 10'b0;
    ALUOp = 3'b000;
    case (opcode)
      6'b000000: begin RegDst = 1; RegWrite = 1; ALUOp = 3'b010; end
      6'b001000: begin ALUSrc = 1; RegWrite = 1; end                               // addi
      6'b001100: begin ALUSrc = 1; RegWrite = 1; ZeroExt = 1; ALUOp = 3'b011; end   // andi NEW
      6'b001101: begin ALUSrc = 1; RegWrite = 1; ZeroExt = 1; ALUOp = 3'b100; end   // ori  NEW
      6'b100011: begin ALUSrc = 1; MemtoReg = 1; RegWrite = 1; MemRead = 1; end     // lw
      6'b101011: begin ALUSrc = 1; MemWrite = 1; end                                // sw
      6'b000100: begin Branch = 1; ALUOp = 3'b001; end                              // beq
      6'b000101: begin BranchNE = 1; ALUOp = 3'b001; end                            // bne  NEW
      6'b000010: Jump = 1;                                                          // j
      default: ;
    endcase
  end
endmodule

module MIPS_Extended (
  output [31:0] PC, Instr, ALUResult, WriteData,
  input         clk, rst
);
  wire RegDst, ALUSrc, MemtoReg, RegWrite, MemRead, MemWrite, Branch, BranchNE, Jump, ZeroExt, Zero;
  wire [2:0]  ALUOp;
  wire [3:0]  ALUControl;
  wire [31:0] PCPlus4, BranchTarget, NextPC, ReadData1, ReadData2, Imm32, SrcB, MemReadData;
  wire [4:0]  WriteReg;
  wire        PCSrc;

  ControlUnit_ext cu (.RegDst(RegDst), .ALUSrc(ALUSrc), .MemtoReg(MemtoReg), .RegWrite(RegWrite),
                      .MemRead(MemRead), .MemWrite(MemWrite), .Branch(Branch), .BranchNE(BranchNE),
                      .Jump(Jump), .ZeroExt(ZeroExt), .ALUOp(ALUOp), .opcode(Instr[31:26]));
  ProgramCounter    pcreg (.PC(PC), .NextPC(NextPC), .clk(clk), .rst(rst));
  InstructionMemory imem  (.instr(Instr), .addr(PC));
  assign PCPlus4  = PC + 32'd4;
  assign WriteReg = RegDst ? Instr[15:11] : Instr[20:16];
  RegisterFile rf (.ReadData1(ReadData1), .ReadData2(ReadData2), .WriteData(WriteData),
                   .ReadReg1(Instr[25:21]), .ReadReg2(Instr[20:16]), .WriteReg(WriteReg),
                   .RegWrite(RegWrite), .clk(clk), .rst(rst));
  assign Imm32 = ZeroExt ? {16'b0, Instr[15:0]} : {{16{Instr[15]}}, Instr[15:0]};  // NEW
  assign SrcB  = ALUSrc ? Imm32 : ReadData2;
  ALUControl_ext ac  (.ALUControl(ALUControl), .ALUOp(ALUOp), .funct(Instr[5:0]));
  ALU_ext        alu (.Result(ALUResult), .Zero(Zero), .A(ReadData1), .B(SrcB),
                      .shamt(Instr[10:6]), .ALUControl(ALUControl));
  DataMemory dmem (.ReadData(MemReadData), .Address(ALUResult), .WriteData(ReadData2),
                   .clk(clk), .MemWrite(MemWrite), .MemRead(MemRead));
  assign WriteData    = MemtoReg ? MemReadData : ALUResult;
  assign BranchTarget = PCPlus4 + (Imm32 << 2);
  assign PCSrc        = (Branch & Zero) | (BranchNE & ~Zero);                        // NEW
  assign NextPC       = Jump  ? {PCPlus4[31:28], Instr[25:0], 2'b00} :
                        PCSrc ? BranchTarget : PCPlus4;
endmodule
