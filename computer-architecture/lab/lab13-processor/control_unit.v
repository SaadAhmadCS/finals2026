`timescale 1ns/1ps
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
