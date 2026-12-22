// =====================================================================================
//  Single-cycle MIPS processor - complete design in ONE file for EDA Playground
//  Paste into the design.sv pane. Add a file named program.mem (machine code, 1 word/line).
//  Simulator: Icarus Verilog 12.0. Tick "Open EPWave after run" to see the waveform.
//  Instructions: add sub and or nor slt sll srl jr | addi andi ori slti lui lw sw beq bne | j jal
// =====================================================================================
`timescale 1ns/1ps

// ------------------------------ program_counter.v ------------------------------
// program_counter.v - 32-bit program counter (PC) register.
// Loads NextPC on every rising clock edge; synchronous active-high reset sets PC = 0.
module ProgramCounter (
  output reg [31:0] PC,
  input      [31:0] NextPC,
  input             clk, rst
);
  always @(posedge clk)
    if (rst) PC <= 32'd0;
    else     PC <= NextPC;
endmodule

// ------------------------------ instruction_memory.v ------------------------------
// instruction_memory.v - 256 x 32-bit instruction ROM (1 KB).
// The program is loaded from a hex file (one 32-bit word per line) with $readmemh.
// The PC is a byte address, so the word index is addr[9:2] (instructions are 4 bytes).
// Empty words are 0x00000000 = sll $0,$0,0, which is a NOP.
module InstructionMemory #(parameter MEMFILE = "program.mem") (
  output [31:0] Instr,
  input  [31:0] Addr
);
  reg [31:0] mem [0:255];
  integer i;
  initial begin
    for (i = 0; i < 256; i = i + 1) mem[i] = 32'h0000_0000;
    $readmemh(MEMFILE, mem);
  end
  assign Instr = mem[Addr[9:2]];          // combinational (asynchronous) read
endmodule

// ------------------------------ register_file.v ------------------------------
// register_file.v - 32 x 32-bit MIPS register file.
// Two asynchronous read ports (rs, rt), one synchronous write port (on posedge clk when RegWrite).
// Register $0 always reads as zero and writes to it are ignored.
module RegisterFile (
  output [31:0] ReadData1, ReadData2,
  input  [4:0]  ReadReg1, ReadReg2, WriteReg,
  input  [31:0] WriteData,
  input         RegWrite, clk, rst
);
  reg [31:0] regs [0:31];
  integer i;
  always @(posedge clk) begin
    if (rst)
      for (i = 0; i < 32; i = i + 1) regs[i] <= 32'd0;
    else if (RegWrite && WriteReg != 5'd0)
      regs[WriteReg] <= WriteData;
  end
  assign ReadData1 = (ReadReg1 == 5'd0) ? 32'd0 : regs[ReadReg1];
  assign ReadData2 = (ReadReg2 == 5'd0) ? 32'd0 : regs[ReadReg2];
endmodule

// ------------------------------ sign_extend.v ------------------------------
// sign_extend.v - immediate extension unit.
// ZeroExt = 0: sign extension (copy bit 15 into the upper 16 bits) for addi, slti, lw, sw, beq, bne.
// ZeroExt = 1: zero extension (upper 16 bits = 0) for the logical immediates andi and ori.
module SignExtend (
  output [31:0] Out,
  input  [15:0] In,
  input         ZeroExt
);
  assign Out = ZeroExt ? {16'b0, In} : {{16{In[15]}}, In};
endmodule

// ------------------------------ mux.v ------------------------------
// mux.v - parameterised multiplexers used throughout the datapath.

// 2-to-1 multiplexer: Y = S ? D1 : D0
module Mux2 #(parameter W = 32) (
  output [W-1:0] Y,
  input  [W-1:0] D0, D1,
  input          S
);
  assign Y = S ? D1 : D0;
endmodule

// 3-to-1 multiplexer (2-bit select; select 11 also gives D0)
module Mux3 #(parameter W = 32) (
  output [W-1:0] Y,
  input  [W-1:0] D0, D1, D2,
  input  [1:0]   S
);
  assign Y = (S == 2'b01) ? D1 :
             (S == 2'b10) ? D2 : D0;
endmodule

// ------------------------------ alu.v ------------------------------
// alu.v - 32-bit ALU.
// ALUControl codes (the first five are the Lab 11 codes):
//   0000 AND   0001 OR   0010 ADD   0110 SUB   0111 SLT (signed)
//   1100 NOR   0011 SLL  0100 SRL   0101 LUI (B << 16)
// Shifts move operand B (register rt) by Shamt = instr[10:6].
// Zero = 1 when Result == 0; beq/bne use it after a subtraction.
module ALU (
  output reg [31:0] Result,
  output            Zero,
  input      [31:0] A, B,
  input      [4:0]  Shamt,
  input      [3:0]  ALUControl
);
  always @(*) begin
    case (ALUControl)
      4'b0000: Result = A & B;
      4'b0001: Result = A | B;
      4'b0010: Result = A + B;
      4'b0110: Result = A - B;
      4'b0111: Result = ($signed(A) < $signed(B)) ? 32'd1 : 32'd0;
      4'b1100: Result = ~(A | B);
      4'b0011: Result = B << Shamt;
      4'b0100: Result = B >> Shamt;
      4'b0101: Result = {B[15:0], 16'b0};
      default: Result = 32'd0;
    endcase
  end
  assign Zero = (Result == 32'd0);
endmodule

// ------------------------------ alu_control.v ------------------------------
// alu_control.v - ALU control unit (second level of decoding).
// ALUOp comes from the main control unit; for R-type (ALUOp = 010) the funct field decides.
//   ALUOp 000 add  (lw, sw, addi)      ALUOp 001 sub (beq, bne)     ALUOp 010 use funct (R-type)
//   ALUOp 011 and  (andi)              ALUOp 100 or  (ori)          ALUOp 101 slt (slti)
//   ALUOp 110 lui
// The first three codes are Lab 13's 2-bit ALUOp (00, 01, 10) with a 0 in front.
module ALUControlUnit (
  output reg [3:0] ALUControl,
  input      [2:0] ALUOp,
  input      [5:0] Funct
);
  always @(*) begin
    case (ALUOp)
      3'b000: ALUControl = 4'b0010;                 // add
      3'b001: ALUControl = 4'b0110;                 // sub
      3'b010: case (Funct)                          // R-type
                6'b100000: ALUControl = 4'b0010;    // add
                6'b100010: ALUControl = 4'b0110;    // sub
                6'b100100: ALUControl = 4'b0000;    // and
                6'b100101: ALUControl = 4'b0001;    // or
                6'b100111: ALUControl = 4'b1100;    // nor
                6'b101010: ALUControl = 4'b0111;    // slt
                6'b000000: ALUControl = 4'b0011;    // sll
                6'b000010: ALUControl = 4'b0100;    // srl
                default:   ALUControl = 4'b0010;    // jr and unknown: harmless add
              endcase
      3'b011: ALUControl = 4'b0000;                 // andi
      3'b100: ALUControl = 4'b0001;                 // ori
      3'b101: ALUControl = 4'b0111;                 // slti
      3'b110: ALUControl = 4'b0101;                 // lui
      default: ALUControl = 4'b0010;
    endcase
  end
endmodule

// ------------------------------ data_memory.v ------------------------------
// data_memory.v - 256 x 32-bit data RAM (1 KB).
// Byte address, word index = Address[9:2]. Write is synchronous (posedge clk when MemWrite);
// read is asynchronous and enabled by MemRead (gives 0 otherwise).
module DataMemory (
  output [31:0] ReadData,
  input  [31:0] Address, WriteData,
  input         MemWrite, MemRead, clk
);
  reg [31:0] mem [0:255];
  integer i;
  initial for (i = 0; i < 256; i = i + 1) mem[i] = 32'd0;
  always @(posedge clk)
    if (MemWrite) mem[Address[9:2]] <= WriteData;
  assign ReadData = MemRead ? mem[Address[9:2]] : 32'd0;
endmodule

// ------------------------------ control_unit.v ------------------------------
// control_unit.v - main control unit (combinational).
// Decodes opcode = Instr[31:26] (and funct = Instr[5:0] only to recognise jr).
//
// RegDst   : 00 rt, 01 rd, 10 $ra (31, for jal)          -> write register mux
// ALUSrc   : 0 register rt, 1 extended immediate          -> ALU input B mux
// MemtoReg : 00 ALU result, 01 memory data, 10 PC + 4     -> write data mux
// RegWrite, MemRead, MemWrite : register / memory enables
// Branch (beq), BranchNE (bne), Jump (j, jal), JumpReg (jr) : next-PC control
// ZeroExt  : zero-extend the immediate (andi, ori)
// ALUOp    : see alu_control.v
module ControlUnit (
  output reg [1:0] RegDst, MemtoReg,
  output reg       ALUSrc, RegWrite, MemRead, MemWrite,
  output reg       Branch, BranchNE, Jump, JumpReg, ZeroExt,
  output reg [2:0] ALUOp,
  input      [5:0] Opcode, Funct
);
  always @(*) begin
    // defaults: an unknown opcode changes no register, no memory and does not jump
    RegDst = 2'b00; MemtoReg = 2'b00; ALUSrc = 0; RegWrite = 0; MemRead = 0; MemWrite = 0;
    Branch = 0; BranchNE = 0; Jump = 0; JumpReg = 0; ZeroExt = 0; ALUOp = 3'b000;
    case (Opcode)
      6'b000000: begin                                         // R-type
                   if (Funct == 6'b001000) JumpReg = 1;        // jr: PC = rs, no write
                   else begin RegDst = 2'b01; RegWrite = 1; end
                   ALUOp = 3'b010;
                 end
      6'b100011: begin ALUSrc = 1; MemtoReg = 2'b01; RegWrite = 1; MemRead = 1; end  // lw
      6'b101011: begin ALUSrc = 1; MemWrite = 1; end                                  // sw
      6'b000100: begin Branch = 1;   ALUOp = 3'b001; end                              // beq
      6'b000101: begin BranchNE = 1; ALUOp = 3'b001; end                              // bne
      6'b001000: begin ALUSrc = 1; RegWrite = 1; end                                  // addi
      6'b001010: begin ALUSrc = 1; RegWrite = 1; ALUOp = 3'b101; end                  // slti
      6'b001100: begin ALUSrc = 1; RegWrite = 1; ZeroExt = 1; ALUOp = 3'b011; end     // andi
      6'b001101: begin ALUSrc = 1; RegWrite = 1; ZeroExt = 1; ALUOp = 3'b100; end     // ori
      6'b001111: begin ALUSrc = 1; RegWrite = 1; ALUOp = 3'b110; end                  // lui
      6'b000010: begin Jump = 1; end                                                  // j
      6'b000011: begin Jump = 1; RegWrite = 1; RegDst = 2'b10; MemtoReg = 2'b10; end  // jal
      default: ;
    endcase
  end
endmodule

// ------------------------------ datapath.v ------------------------------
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

// ------------------------------ mips_cpu.v ------------------------------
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
