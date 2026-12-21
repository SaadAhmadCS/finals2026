`timescale 1ns/1ps
// Lab 11 Task 3: sign extension by concatenation (copy bit 15 into the top 16 bits)
module SignExtend (
  output [31:0] out,
  input  [15:0] in
);
  assign out = {{16{in[15]}}, in};
endmodule
