`timescale 1ns/1ps
// Lab 10 Task 1: 4 x 8 register file, structural (registers + decoder + muxes)

// Register with enable and synchronous active-high reset (Lab 8), width parameter
module Register #(parameter WIDTH = 8) (
  output reg [WIDTH-1:0] Q,
  input      [WIDTH-1:0] D,
  input                  clk, rst, en
);
  always @(posedge clk)
    if (rst)     Q <= {WIDTH{1'b0}};   // reset has priority
    else if (en) Q <= D;               // load
                                       // else hold
endmodule

// 2-to-4 decoder with enable: Y[i] is the load enable of register i
module Decoder_2to4 (
  output reg [3:0] Y,
  input      [1:0] A,
  input            En
);
  always @(*) begin
    Y = 4'b0000;
    if (En) Y[A] = 1'b1;
  end
endmodule

// 4:1 multiplexer, 8 bits wide
module Mux4to1_8 (
  output [7:0] Y,
  input  [7:0] I0, I1, I2, I3,
  input  [1:0] S
);
  assign Y = (S == 2'd0) ? I0 :
             (S == 2'd1) ? I1 :
             (S == 2'd2) ? I2 : I3;
endmodule

module RegFile_4x8_struct (
  output [7:0] ReadData1, ReadData2,
  input  [7:0] WriteData,
  input  [1:0] ReadReg1, ReadReg2, WriteReg,
  input        RegWrite, clk, rst
);
  wire [3:0] load;
  wire [7:0] q0, q1, q2, q3;
  Decoder_2to4 dec (.Y(load), .A(WriteReg), .En(RegWrite));
  Register #(8) r0 (.Q(q0), .D(WriteData), .clk(clk), .rst(rst), .en(load[0]));
  Register #(8) r1 (.Q(q1), .D(WriteData), .clk(clk), .rst(rst), .en(load[1]));
  Register #(8) r2 (.Q(q2), .D(WriteData), .clk(clk), .rst(rst), .en(load[2]));
  Register #(8) r3 (.Q(q3), .D(WriteData), .clk(clk), .rst(rst), .en(load[3]));
  Mux4to1_8 m1 (.Y(ReadData1), .I0(q0), .I1(q1), .I2(q2), .I3(q3), .S(ReadReg1));
  Mux4to1_8 m2 (.Y(ReadData2), .I0(q0), .I1(q1), .I2(q2), .I3(q3), .S(ReadReg2));
endmodule
