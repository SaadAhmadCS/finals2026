`timescale 1ns/1ps
// tb_alu.v - unit test: ALU operations and the Zero flag.
module tb_alu;
  reg  [31:0] A, B; reg [4:0] Shamt; reg [3:0] Ctl;
  wire [31:0] Y; wire Zero;
  integer errors = 0, checks = 0;
  ALU dut (.Result(Y), .Zero(Zero), .A(A), .B(B), .Shamt(Shamt), .ALUControl(Ctl));
  task t(input [3:0] c, input [31:0] a, input [31:0] b, input [4:0] s, input [31:0] exp, input z);
    begin
      Ctl = c; A = a; B = b; Shamt = s; #1; checks = checks + 1;
      if (Y !== exp || Zero !== z) begin
        errors = errors + 1;
        $display("  FAIL ctl=%b A=%h B=%h -> %h Z=%b (expected %h Z=%b)", c, a, b, Y, Zero, exp, z);
      end else $display("  PASS ctl=%b A=%h B=%h -> %h Z=%b", c, a, b, Y, Zero);
    end
  endtask
  initial begin
    $display("=== ALU unit test ===");
    t(4'b0000, 32'hF0F0, 32'h0FF0, 0, 32'h00F0, 0);           // AND
    t(4'b0001, 32'hF000, 32'h000F, 0, 32'hF00F, 0);           // OR
    t(4'b0010, 5, 10, 0, 15, 0);                              // ADD
    t(4'b0010, 32'hFFFFFFFF, 1, 0, 0, 1);                     // ADD wraps to 0, Zero = 1
    t(4'b0110, 10, 5, 0, 5, 0);                               // SUB
    t(4'b0110, 7, 7, 0, 0, 1);                                // SUB equal -> Zero (beq)
    t(4'b0111, -3, 2, 0, 1, 0);                               // SLT signed -3 < 2
    t(4'b0111, 2, -3, 0, 0, 1);                               // SLT 2 < -3 false
    t(4'b1100, 0, 0, 0, 32'hFFFFFFFF, 0);                     // NOR
    t(4'b0011, 0, 32'h78, 4, 32'h780, 0);                     // SLL by 4
    t(4'b0100, 0, 32'h12345678, 16, 32'h1234, 0);             // SRL by 16
    t(4'b0101, 0, 32'h1234, 0, 32'h12340000, 0);              // LUI
    if (errors == 0) $display("ALU: ALL %0d CHECKS PASSED", checks);
    else $display("ALU: %0d OF %0d CHECKS FAILED", errors, checks);
    $finish;
  end
endmodule
