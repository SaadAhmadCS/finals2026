`timescale 1ns/1ps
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
