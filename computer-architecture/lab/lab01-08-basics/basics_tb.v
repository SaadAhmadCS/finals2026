`timescale 1ns/1ps
module basics_tb;
  reg  [3:0] A, B, ctrl; reg S;
  wire [3:0] Rd, Rs, Y; wire Vd, Zd, Vs, Zs, V, Z;
  reg  [7:0] D; reg [2:0] sel; wire my;
  reg  clk = 0, rst, SI, en; reg [31:0] Din;
  wire [3:0] Q4; wire [31:0] Q32;
  integer i, errors = 0;
  add_sub_4bit_dataflow   d1 (Rd, Vd, Zd, A, B, S);
  add_sub_4bit_structural s1 (Rs, Vs, Zs, A, B, S);
  alu4 alu (Y, V, Z, A, B, ctrl);
  mux8x1_dataflow m (my, D, sel);
  shift_reg4 sr (Q4, SI, clk, rst);
  reg32 r (Q32, Din, clk, rst, en);
  always #10 clk = ~clk;

  task alucheck(input [3:0] c, input [3:0] a, input [3:0] b, input [3:0] ey, input ev, input ez);
    begin
      ctrl = c; A = a; B = b; #5;
      if (Y === ey && V === ev && Z === ez) $display("PASS ALU %b %b %b -> %b V=%b Z=%b", c, a, b, Y, V, Z);
      else begin $display("FAIL ALU %b %b %b -> %b V=%b Z=%b", c, a, b, Y, V, Z); errors = errors + 1; end
    end
  endtask

  initial begin
    // Lab 4: compare dataflow and structural for all 512 input combinations
    for (i = 0; i < 512; i = i + 1) begin
      {S, A, B} = i; #1;
      if ({Rd, Vd, Zd} !== {Rs, Vs, Zs}) errors = errors + 1;
    end
    $display("Lab 4: dataflow vs structural mismatches = %0d", errors);
    // Lab 6 table
    alucheck(4'b0010, 4'd3, 4'd2, 4'b0101, 0, 0);    // 3 + 2
    alucheck(4'b0010, 4'd7, 4'd1, 4'b1000, 1, 0);    // 7 + 1 overflow
    alucheck(4'b0010, 4'b1000, 4'b1111, 4'b0111, 1, 0); // -8 + -1 overflow
    alucheck(4'b0110, 4'd3, 4'd3, 4'b0000, 0, 1);    // 3 - 3
    alucheck(4'b0110, 4'b1000, 4'd1, 4'b0111, 1, 0); // -8 - 1 overflow
    alucheck(4'b0000, 4'b0101, 4'b1010, 4'b0000, 0, 1); // AND
    alucheck(4'b1100, 4'b0101, 4'b0011, 4'b1000, 0, 0); // NOR
    alucheck(4'b1101, 4'b0101, 4'b0011, 4'b1110, 0, 0); // NAND
    alucheck(4'b0011, 4'b0101, 4'b0011, 4'b0110, 0, 0); // XOR
    // Lab 3 mux: every select value
    D = 8'b1011_0010;
    for (i = 0; i < 8; i = i + 1) begin sel = i; #1;
      if (my !== D[i]) begin errors = errors + 1; $display("FAIL mux S=%0d", i); end end
    $display("Lab 3: mux checked for all 8 selects");
    // Lab 8 sequential
    rst = 1; en = 0; SI = 0; Din = 0; @(negedge clk); rst = 0;
    SI = 1; @(negedge clk); $display("shift: %b", Q4);
    SI = 0; @(negedge clk); $display("shift: %b", Q4);
    SI = 1; @(negedge clk); $display("shift: %b", Q4);
    SI = 1; @(negedge clk); $display("shift: %b (pattern 1,0,1,1 entered at MSB)", Q4);
    en = 1; Din = 32'hABCD1234; @(negedge clk); $display("reg32 load: %h", Q32);
    en = 0; Din = 32'h0;        @(negedge clk); $display("reg32 hold: %h", Q32);
    rst = 1;                    @(negedge clk); $display("reg32 reset (en=0): %h", Q32);
    $display("Total errors = %0d", errors);
    $finish;
  end
endmodule
