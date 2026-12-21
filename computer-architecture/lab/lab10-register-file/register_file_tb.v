`timescale 1ns/1ps
// Lab 10 Task 3: self-checking test bench, checks (a) to (g)
module RegisterFile_tb;
  reg         clk = 0, rst, RegWrite;
  reg  [4:0]  ReadReg1, ReadReg2, WriteReg;
  reg  [31:0] WriteData;
  wire [31:0] ReadData1, ReadData2;
  integer i, errors = 0;
  RegisterFile uut (.ReadData1(ReadData1), .ReadData2(ReadData2), .WriteData(WriteData),
      .ReadReg1(ReadReg1), .ReadReg2(ReadReg2), .WriteReg(WriteReg),
      .RegWrite(RegWrite), .clk(clk), .rst(rst));
  always #10 clk = ~clk;

  task check(input [31:0] got, input [31:0] exp, input [8*24-1:0] msg);
    if (got === exp) $display("PASS %0s: %h", msg, got);
    else begin $display("FAIL %0s: got %h expected %h", msg, got, exp); errors = errors + 1; end
  endtask

  initial begin
    $dumpfile("rf.vcd"); $dumpvars(0, RegisterFile_tb);
    // (a) reset
    rst = 1; RegWrite = 0; WriteReg = 0; WriteData = 0; ReadReg1 = 0; ReadReg2 = 0;
    @(negedge clk); rst = 0;
    ReadReg1 = 5; ReadReg2 = 31; #1 check(ReadData1, 0, "(a) R5 after reset"); check(ReadData2, 0, "(a) R31 after reset");
    // (b) write A5A50000 + i into register i
    RegWrite = 1;
    for (i = 1; i < 32; i = i + 1) begin
      WriteReg = i; WriteData = 32'hA5A50000 + i; @(negedge clk);
    end
    RegWrite = 0;
    // (c) port 1 ascending, port 2 descending
    for (i = 1; i < 32; i = i + 1) begin
      ReadReg1 = i; ReadReg2 = 32 - i; #1;
      check(ReadData1, 32'hA5A50000 + i, "(c) port1");
      check(ReadData2, 32'hA5A50000 + (32 - i), "(c) port2");
    end
    // (d) write to $0 has no effect
    RegWrite = 1; WriteReg = 0; WriteData = 32'hFFFFFFFF; @(negedge clk);
    ReadReg1 = 0; #1 check(ReadData1, 0, "(d) $0 stays zero");
    // (e) RegWrite = 0 -> register 5 unchanged
    RegWrite = 0; WriteReg = 5; WriteData = 32'h12345678; @(negedge clk);
    ReadReg1 = 5; #1 check(ReadData1, 32'hA5A50005, "(e) R5 unchanged");
    // (f) read and write same register in the same cycle
    RegWrite = 1; WriteReg = 7; WriteData = 32'hCAFEBABE; ReadReg1 = 7;
    #5 check(ReadData1, 32'hA5A50007, "(f) before edge (old)");
    @(posedge clk); #1 check(ReadData1, 32'hCAFEBABE, "(f) after edge (new)");
    @(negedge clk) RegWrite = 0;
    // (g) same register on both ports
    ReadReg1 = 9; ReadReg2 = 9; #1
    check(ReadData1, 32'hA5A50009, "(g) port1 R9"); check(ReadData2, 32'hA5A50009, "(g) port2 R9");
    $display("Total errors = %0d", errors);
    $finish;
  end
endmodule
