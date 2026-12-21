`timescale 1ns/1ps
module ExecuteUnit_tb;
  reg         clk = 0, rst, RegWrite, RegDst, ALUSrc;
  reg  [1:0]  ALUOp;
  reg  [31:0] instr;
  wire [31:0] ALUResult;
  wire        Zero;
  integer errors = 0;
  ExecuteUnit uut (.ALUResult(ALUResult), .Zero(Zero), .instr(instr), .clk(clk), .rst(rst),
                   .RegWrite(RegWrite), .RegDst(RegDst), .ALUSrc(ALUSrc), .ALUOp(ALUOp));
  always #10 clk = ~clk;

  // apply one instruction at the falling edge; it is written at the next rising edge
  task run(input [31:0] code, input rdst, input asrc, input [1:0] aop,
           input [31:0] expected, input [8*20-1:0] name);
    begin
      instr = code; RegDst = rdst; ALUSrc = asrc; ALUOp = aop; RegWrite = 1;
      #1 $display("%s %0s  result=%0d (expected %0d)", (ALUResult===expected)?"PASS":"FAIL",
                  name, ALUResult, expected);
      if (ALUResult !== expected) errors = errors + 1;
      @(negedge clk);
    end
  endtask

  initial begin
    rst = 1; RegWrite = 0; RegDst = 0; ALUSrc = 0; ALUOp = 0; instr = 0;
    @(negedge clk) rst = 0;
    run(32'h20080005, 0, 1, 2'b00,  5, "addi $t0,$zero,5");
    run(32'h2009000A, 0, 1, 2'b00, 10, "addi $t1,$zero,10");
    run(32'h01095020, 1, 0, 2'b10, 15, "add $t2,$t0,$t1");
    run(32'h01285822, 1, 0, 2'b10,  5, "sub $t3,$t1,$t0");
    run(32'h01096024, 1, 0, 2'b10,  0, "and $t4,$t0,$t1");
    run(32'h01096825, 1, 0, 2'b10, 15, "or $t5,$t0,$t1");
    run(32'h0109702A, 1, 0, 2'b10,  1, "slt $t6,$t0,$t1");
    $display("$t2 = %0d (register file check)", uut.rf.regs[10]);
    $display("Total errors = %0d", errors);
    $finish;
  end
endmodule
