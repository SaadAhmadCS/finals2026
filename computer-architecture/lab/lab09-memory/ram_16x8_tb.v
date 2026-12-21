`timescale 1ns/1ps
module RAM_16x8_tb;
  reg        clk = 0, we;
  reg  [3:0] addr;
  reg  [7:0] din;
  wire [7:0] dout;
  integer i, errors;
  RAM_16x8 uut (.dout(dout), .din(din), .addr(addr), .clk(clk), .we(we));
  always #10 clk = ~clk;              // period 20, rising edges at 10, 30, 50 ...
  initial begin
    $dumpfile("ram.vcd"); $dumpvars(0, RAM_16x8_tb);
    errors = 0;
    // (a) write {i,i} into location i; inputs change at the falling edge
    we = 1;
    for (i = 0; i < 16; i = i + 1) begin
      addr = i; din = {i[3:0], i[3:0]};
      @(negedge clk);
    end
    // (b) read back and compare
    we = 0;
    for (i = 0; i < 16; i = i + 1) begin
      addr = i; #1;
      if (dout === {i[3:0], i[3:0]}) $display("PASS read mem[%0d] = %h", i, dout);
      else begin $display("FAIL read mem[%0d] = %h", i, dout); errors = errors + 1; end
    end
    // (c) we = 0 while din changes: nothing must change
    addr = 4'd5;
    repeat (3) begin din = $random; @(negedge clk); end
    if (dout === 8'h55) $display("PASS no write while we=0 (mem[5]=%h)", dout);
    else begin $display("FAIL mem[5] changed to %h", dout); errors = errors + 1; end
    // (d) write happens only at the rising edge
    @(negedge clk); addr = 4'd7; din = 8'hC3; we = 1;
    #5  $display("%s before edge mem[7]=%h (old 77)", (dout===8'h77)?"PASS":"FAIL", dout);
    @(posedge clk); #1;
    $display("%s after edge mem[7]=%h (new C3)",  (dout===8'hC3)?"PASS":"FAIL", dout);
    we = 0;
    $display("Done, errors = %0d", errors);
    $finish;
  end
endmodule
