`timescale 1ns/1ps
module ControlUnit_tb;
  reg  [5:0] opcode;
  wire RegDst, ALUSrc, MemtoReg, RegWrite, MemRead, MemWrite, Branch, Jump;
  wire [1:0] ALUOp;
  ControlUnit uut (.RegDst(RegDst), .ALUSrc(ALUSrc), .MemtoReg(MemtoReg), .RegWrite(RegWrite),
                   .MemRead(MemRead), .MemWrite(MemWrite), .Branch(Branch), .Jump(Jump),
                   .ALUOp(ALUOp), .opcode(opcode));
  task show(input [5:0] op, input [8*6-1:0] name);
    begin
      opcode = op; #10;
      $display("%0s op=%b RegDst=%b ALUSrc=%b MemtoReg=%b RegWrite=%b MemRead=%b MemWrite=%b Branch=%b Jump=%b ALUOp=%b",
               name, op, RegDst, ALUSrc, MemtoReg, RegWrite, MemRead, MemWrite, Branch, Jump, ALUOp);
    end
  endtask
  initial begin
    show(6'b000000, "R-type"); show(6'b001000, "addi");  show(6'b100011, "lw");
    show(6'b101011, "sw");     show(6'b000100, "beq");   show(6'b000010, "j");
    show(6'b111111, "bad");    // unknown: RegWrite = MemWrite = 0
    $finish;
  end
endmodule
