`timescale 1ns/1ps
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
