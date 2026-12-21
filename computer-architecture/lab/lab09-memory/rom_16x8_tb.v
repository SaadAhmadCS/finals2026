`timescale 1ns/1ps
module ROM_16x8_tb;
  reg  [3:0] addr;
  wire [7:0] data;
  integer i;
  ROM_16x8 uut (.data(data), .addr(addr));
  initial begin
    $dumpfile("rom16.vcd"); $dumpvars(0, ROM_16x8_tb);
    for (i = 0; i < 16; i = i + 1) begin
      addr = i; #10;
      $display("addr=%h data=%h (%0d)", addr, data, data);
    end
    $finish;
  end
endmodule
