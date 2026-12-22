`timescale 1ns/1ps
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
