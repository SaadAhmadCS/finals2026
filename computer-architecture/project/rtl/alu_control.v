`timescale 1ns/1ps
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
