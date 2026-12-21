`timescale 1ns/1ps
// ===== Complete single-cycle MIPS in ONE file (paste into EDA Playground design pane) =====
// Put program.mem in the same place (EDA Playground: add a new file named program.mem).

// ---------- from register_file.v ----------
// Lab 10 Task 2: 32 x 32 MIPS register file (behavioral)
// Rules: 2 asynchronous reads, 1 synchronous write, $0 always zero,
//        active-high synchronous reset clears all registers.
module RegisterFile (
  output [31:0] ReadData1, ReadData2,
  input  [31:0] WriteData,
  input  [4:0]  ReadReg1, ReadReg2, WriteReg,
  input         RegWrite, clk, rst
);
  reg [31:0] regs [0:31];
  integer i;
  always @(posedge clk) begin
    if (rst)
      for (i = 0; i < 32; i = i + 1) regs[i] <= 32'b0;
    else if (RegWrite && WriteReg != 5'd0)      // writes to $0 are ignored
      regs[WriteReg] <= WriteData;
  end
  assign ReadData1 = (ReadReg1 == 5'd0) ? 32'b0 : regs[ReadReg1];
  assign ReadData2 = (ReadReg2 == 5'd0) ? 32'b0 : regs[ReadReg2];
endmodule

// ---------- from alu.v ----------
// Lab 11 Task 1: 32-bit MIPS ALU
//  0000 AND | 0001 OR | 0010 ADD | 0110 SUB | 0111 SLT (signed)
module ALU (
  output reg [31:0] Result,
  output            Zero,
  input      [31:0] A, B,
  input      [3:0]  ALUControl
);
  always @(*)
    case (ALUControl)
      4'b0000: Result = A & B;
      4'b0001: Result = A | B;
      4'b0010: Result = A + B;
      4'b0110: Result = A - B;
      4'b0111: Result = ($signed(A) < $signed(B)) ? 32'd1 : 32'd0;
      4'b1100: Result = ~(A | B);            // NOR (extra, harmless)
      default: Result = 32'd0;
    endcase
  assign Zero = (Result == 32'd0);           // used by beq
endmodule

// ---------- from alu_control.v ----------
// Lab 11 Task 2: ALU control from ALUOp and funct
module ALUControlUnit (
  output reg [3:0] ALUControl,
  input      [1:0] ALUOp,
  input      [5:0] funct
);
  always @(*)
    case (ALUOp)
      2'b00: ALUControl = 4'b0010;            // lw, sw, addi -> add
      2'b01: ALUControl = 4'b0110;            // beq -> subtract
      2'b10: case (funct)                     // R-type
               6'b100000: ALUControl = 4'b0010; // add
               6'b100010: ALUControl = 4'b0110; // sub
               6'b100100: ALUControl = 4'b0000; // and
               6'b100101: ALUControl = 4'b0001; // or
               6'b101010: ALUControl = 4'b0111; // slt
               default:   ALUControl = 4'b0000;
             endcase
      default: ALUControl = 4'b0000;
    endcase
endmodule

// ---------- from sign_extend.v ----------
// Lab 11 Task 3: sign extension by concatenation (copy bit 15 into the top 16 bits)
module SignExtend (
  output [31:0] out,
  input  [15:0] in
);
  assign out = {{16{in[15]}}, in};
endmodule

// ---------- from data_memory.v ----------
// Lab 9 Task 4 / Lab 12 Task 2: 256 x 32 data memory, byte address, word selected by Address[9:2]
module DataMemory (
  output [31:0] ReadData,
  input  [31:0] Address, WriteData,
  input         clk, MemWrite, MemRead
);
  reg [31:0] mem [0:255];
  integer i;
  initial for (i = 0; i < 256; i = i + 1) mem[i] = 32'h0;   // simulation start value
  always @(posedge clk)
    if (MemWrite) mem[Address[9:2]] <= WriteData;           // synchronous write
  assign ReadData = MemRead ? mem[Address[9:2]] : 32'h0;    // asynchronous read
endmodule

// ---------- from fetch.v ----------
// Lab 12 Task 1: program counter, PC + 4 adder and instruction memory

module ProgramCounter (
  output reg [31:0] PC,
  input      [31:0] NextPC,
  input             clk, rst
);
  always @(posedge clk)
    if (rst) PC <= 32'd0;          // synchronous reset
    else     PC <= NextPC;
endmodule

module InstructionMemory (
  output [31:0] instr,
  input  [31:0] addr
);
  reg [31:0] mem [0:255];
  integer i;
  initial begin
    for (i = 0; i < 256; i = i + 1) mem[i] = 32'h0;
    $readmemh("program.mem", mem);
  end
  assign instr = mem[addr[9:2]];   // byte address -> word index
endmodule

// fetch unit used for Task 1: PC -> PC + 4 every cycle
module FetchUnit (
  output [31:0] PC, instr,
  input         clk, rst
);
  wire [31:0] PCPlus4 = PC + 32'd4;
  ProgramCounter    pcreg (.PC(PC), .NextPC(PCPlus4), .clk(clk), .rst(rst));
  InstructionMemory imem  (.instr(instr), .addr(PC));
endmodule

// ---------- from datapath.v ----------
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

// ---------- from control_unit.v ----------
// Lab 13 Task 1: main control unit (combinational, decodes opcode = instr[31:26])
module ControlUnit (
  output reg       RegDst, ALUSrc, MemtoReg, RegWrite, MemRead, MemWrite, Branch, Jump,
  output reg [1:0] ALUOp,
  input      [5:0] opcode
);
  always @(*) begin
    // safe defaults: an unknown opcode writes nothing
    RegDst = 0; ALUSrc = 0; MemtoReg = 0; RegWrite = 0;
    MemRead = 0; MemWrite = 0; Branch = 0; Jump = 0; ALUOp = 2'b00;
    case (opcode)
      6'b000000: begin RegDst = 1; RegWrite = 1; ALUOp = 2'b10; end           // R-type
      6'b001000: begin ALUSrc = 1; RegWrite = 1; end                          // addi
      6'b100011: begin ALUSrc = 1; MemtoReg = 1; RegWrite = 1; MemRead = 1; end // lw
      6'b101011: begin ALUSrc = 1; MemWrite = 1; end                          // sw
      6'b000100: begin Branch = 1; ALUOp = 2'b01; end                         // beq
      6'b000010: begin Jump = 1; end                                          // j
      default: ;                                                              // keep defaults
    endcase
  end
endmodule

// ---------- from mips_single_cycle.v ----------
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
