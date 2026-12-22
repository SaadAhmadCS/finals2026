`timescale 1ns/1ps
// mux.v - parameterised multiplexers used throughout the datapath.

// 2-to-1 multiplexer: Y = S ? D1 : D0
module Mux2 #(parameter W = 32) (
  output [W-1:0] Y,
  input  [W-1:0] D0, D1,
  input          S
);
  assign Y = S ? D1 : D0;
endmodule

// 3-to-1 multiplexer (2-bit select; select 11 also gives D0)
module Mux3 #(parameter W = 32) (
  output [W-1:0] Y,
  input  [W-1:0] D0, D1, D2,
  input  [1:0]   S
);
  assign Y = (S == 2'b01) ? D1 :
             (S == 2'b10) ? D2 : D0;
endmodule
