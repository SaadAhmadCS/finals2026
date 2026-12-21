`timescale 1ns/1ps
module FetchUnit_tb;
  reg clk = 0, rst;
  wire [31:0] PC, instr;
  FetchUnit uut (.PC(PC), .instr(instr), .clk(clk), .rst(rst));
  always #10 clk = ~clk;
  initial begin
    rst = 1; @(negedge clk) rst = 0;
    repeat (9) begin
      #1 $display("PC=%h instr=%h", PC, instr);
      @(negedge clk);
    end
    $finish;
  end
endmodule
