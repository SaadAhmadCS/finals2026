`timescale 1ns/1ps
// Tests Tasks 1-3: ALU, ALU control, sign extension (self-checking)
module ALU_tb;
  reg  [31:0] A, B;
  reg  [3:0]  ALUControl;
  wire [31:0] Result;
  wire        Zero;
  reg  [1:0]  ALUOp;  reg [5:0] funct;  wire [3:0] ctl;
  reg  [15:0] imm;    wire [31:0] ext;
  integer errors = 0;
  ALU            alu (.Result(Result), .Zero(Zero), .A(A), .B(B), .ALUControl(ALUControl));
  ALUControlUnit ac  (.ALUControl(ctl), .ALUOp(ALUOp), .funct(funct));
  SignExtend     se  (.out(ext), .in(imm));

  task t_alu(input [3:0] c, input [31:0] a, input [31:0] b, input [31:0] exp, input expz);
    begin
      ALUControl = c; A = a; B = b; #10;
      if (Result === exp && Zero === expz)
        $display("PASS ALU ctl=%b A=%h B=%h -> %h Zero=%b", c, a, b, Result, Zero);
      else begin
        $display("FAIL ALU ctl=%b A=%h B=%h -> %h Zero=%b (exp %h %b)", c, a, b, Result, Zero, exp, expz);
        errors = errors + 1;
      end
    end
  endtask
  task t_ctl(input [1:0] op, input [5:0] f, input [3:0] exp);
    begin
      ALUOp = op; funct = f; #10;
      $display("%s ALUOp=%b funct=%b -> %b", (ctl===exp)?"PASS":"FAIL", op, f, ctl);
      if (ctl !== exp) errors = errors + 1;
    end
  endtask
  task t_se(input [15:0] i, input [31:0] exp);
    begin
      imm = i; #10;
      $display("%s SignExtend %h -> %h", (ext===exp)?"PASS":"FAIL", i, ext);
      if (ext !== exp) errors = errors + 1;
    end
  endtask

  initial begin
    t_alu(4'b0000, 32'h0000_00F0, 32'h0000_00FF, 32'h0000_00F0, 0); // and
    t_alu(4'b0001, 32'h0000_00F0, 32'h0000_000F, 32'h0000_00FF, 0); // or
    t_alu(4'b0010, 32'd5,         32'd10,        32'd15,        0); // add
    t_alu(4'b0110, 32'd10,        32'd5,         32'd5,         0); // sub
    t_alu(4'b0110, 32'd9,         32'd9,         32'd0,         1); // sub -> Zero = 1 (beq taken)
    t_alu(4'b0111, 32'd5,         32'd10,        32'd1,         0); // slt 5 < 10
    t_alu(4'b0111, 32'hFFFF_FFFF, 32'd1,         32'd1,         0); // slt -1 < 1 (signed!)
    t_alu(4'b0111, 32'd1,         32'hFFFF_FFFF, 32'd0,         1); // slt 1 < -1 is false
    t_ctl(2'b00, 6'bxxxxxx, 4'b0010);
    t_ctl(2'b01, 6'bxxxxxx, 4'b0110);
    t_ctl(2'b10, 6'b100000, 4'b0010);
    t_ctl(2'b10, 6'b100010, 4'b0110);
    t_ctl(2'b10, 6'b100100, 4'b0000);
    t_ctl(2'b10, 6'b100101, 4'b0001);
    t_ctl(2'b10, 6'b101010, 4'b0111);
    t_se(16'h0005, 32'h0000_0005);
    t_se(16'h7FFF, 32'h0000_7FFF);
    t_se(16'h8000, 32'hFFFF_8000);
    t_se(16'hFFF8, 32'hFFFF_FFF8);
    $display("Total errors = %0d", errors);
    $finish;
  end
endmodule
