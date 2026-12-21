`timescale 1ns/1ps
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
