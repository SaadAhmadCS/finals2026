`timescale 1ns/1ps
// tb_memories.v - unit test: register file ($0 stays 0, write on clock edge only) and data memory.
module tb_memories;
  reg clk = 0, rst = 1, RegWrite = 0, MemWrite = 0, MemRead = 0;
  reg [4:0] RR1, RR2, WR; reg [31:0] WD, Addr, MWD;
  wire [31:0] RD1, RD2, MRD;
  integer errors = 0, checks = 0;
  always #5 clk = ~clk;
  RegisterFile rf (.ReadData1(RD1), .ReadData2(RD2), .ReadReg1(RR1), .ReadReg2(RR2), .WriteReg(WR),
                   .WriteData(WD), .RegWrite(RegWrite), .clk(clk), .rst(rst));
  DataMemory dm (.ReadData(MRD), .Address(Addr), .WriteData(MWD), .MemWrite(MemWrite), .MemRead(MemRead), .clk(clk));
  task c(input [8*28-1:0] what, input [31:0] got, input [31:0] exp);
    begin
      checks = checks + 1;
      if (got === exp) $display("  PASS %0s = %h", what, got);
      else begin errors = errors + 1; $display("  FAIL %0s = %h, expected %h", what, got, exp); end
    end
  endtask
  initial begin
    $display("=== Register file + data memory unit test ===");
    @(posedge clk); #1 rst = 0;
    RegWrite = 1; WR = 8; WD = 32'hCAFE; @(posedge clk); #1;        // $t0 <= CAFE
    WR = 0; WD = 32'h1234; @(posedge clk); #1;                       // write to $0 is ignored
    RegWrite = 0; WR = 9; WD = 32'hBAD; @(posedge clk); #1;          // RegWrite = 0: no write
    RR1 = 8; RR2 = 0; #1;
    c("rf $t0 after write", RD1, 32'hCAFE);
    c("rf $zero stays 0", RD2, 0);
    RR1 = 9; #1; c("rf $t1 not written", RD1, 0);
    MemWrite = 1; Addr = 32'd12; MWD = 32'd55; #1;
    MemRead = 1; c("dmem before clock edge", MRD, 0);                // write waits for the edge
    @(posedge clk); #1 MemWrite = 0;
    c("dmem Mem[12] after edge", MRD, 55);
    MemRead = 0; #1; c("dmem MemRead=0 gives 0", MRD, 0);
    if (errors == 0) $display("MEMORIES: ALL %0d CHECKS PASSED", checks);
    else $display("MEMORIES: %0d OF %0d CHECKS FAILED", errors, checks);
    $finish;
  end
endmodule
