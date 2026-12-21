`timescale 1ns/1ps
module ROM_64x32_tb;
  reg  [5:0]  addr;
  wire [31:0] data;
  integer i;
  ROM_64x32 uut (.data(data), .addr(addr));
  initial begin
    for (i = 0; i <= 8; i = i + 1) begin
      addr = i; #10; $display("addr=%0d instr=%h", addr, data);
    end
    addr = 6'd40; #10; $display("unused addr=%0d instr=%h (expect 00000000)", addr, data);
    $finish;
  end
endmodule
