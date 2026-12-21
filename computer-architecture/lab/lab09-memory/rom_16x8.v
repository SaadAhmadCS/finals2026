`timescale 1ns/1ps
// Lab 9 Task 1: 16 x 8 ROM (case statement) holding Fibonacci numbers (8-bit truncated)
module ROM_16x8 (
  output reg [7:0] data,
  input      [3:0] addr
);
  always @(*)
    case (addr)
      4'h0: data = 8'h00;  4'h1: data = 8'h01;
      4'h2: data = 8'h01;  4'h3: data = 8'h02;
      4'h4: data = 8'h03;  4'h5: data = 8'h05;
      4'h6: data = 8'h08;  4'h7: data = 8'h0D;
      4'h8: data = 8'h15;  4'h9: data = 8'h22;
      4'hA: data = 8'h37;  4'hB: data = 8'h59;
      4'hC: data = 8'h90;  4'hD: data = 8'hE9;
      4'hE: data = 8'h79;  // F(14)=377=0x179 -> truncated to 0x79
      4'hF: data = 8'h62;  // F(15)=610=0x262 -> truncated to 0x62
      default: data = 8'h00;  // no latch
    endcase
endmodule
