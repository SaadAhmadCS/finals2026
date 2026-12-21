`timescale 1ns/1ps
// Labs 1-8 key designs (combinational + sequential basics)

// ---- Lab 1/2: full adder (gate level) and 2:1 mux ----
module full_adder (output Sum, Cout, input A, B, Cin);
  wire x1, x2, x3;
  xor (x1, A, B);
  xor (Sum, x1, Cin);
  and (x2, A, B);
  and (x3, x1, Cin);
  or  (Cout, x2, x3);
endmodule

module mux2x1 (output Y, input A, B, sel);
  assign Y = sel ? B : A;
endmodule

// ---- Lab 3: 8-to-1 mux, dataflow ----
module mux8x1_dataflow (output Y, input [7:0] D, input [2:0] S);
  assign Y = (S == 3'd0) ? D[0] : (S == 3'd1) ? D[1] : (S == 3'd2) ? D[2] :
             (S == 3'd3) ? D[3] : (S == 3'd4) ? D[4] : (S == 3'd5) ? D[5] :
             (S == 3'd6) ? D[6] : D[7];
  // Boolean form: Y = S2'S1'S0'D0 + S2'S1'S0 D1 + ... + S2 S1 S0 D7   (or simply D[S])
endmodule

// ---- Lab 4: 4-bit adder/subtractor with V and Z ----
module add_sub_4bit_dataflow (output [3:0] R, output V, Z, input [3:0] A, B, input S);
  wire [3:0] Bx = B ^ {4{S}};             // S=1 -> invert B
  wire [4:0] T  = {1'b0, A} + {1'b0, Bx} + S;
  assign R = T[3:0];
  assign V = (A[3] & Bx[3] & ~R[3]) | (~A[3] & ~Bx[3] & R[3]);   // signed overflow
  assign Z = ~(R[0] | R[1] | R[2] | R[3]);
endmodule

module add_sub_4bit_structural (output [3:0] R, output V, Z, input [3:0] A, B, input S);
  wire [3:0] Bx;
  wire c1, c2, c3, c4;
  xor (Bx[0], B[0], S); xor (Bx[1], B[1], S); xor (Bx[2], B[2], S); xor (Bx[3], B[3], S);
  full_adder fa0 (R[0], c1, A[0], Bx[0], S);   // S is the carry-in
  full_adder fa1 (R[1], c2, A[1], Bx[1], c1);
  full_adder fa2 (R[2], c3, A[2], Bx[2], c2);
  full_adder fa3 (R[3], c4, A[3], Bx[3], c3);
  xor (V, c3, c4);                              // carry into MSB XOR carry out of MSB
  nor (Z, R[0], R[1], R[2], R[3]);
endmodule

// ---- Lab 5 + 6: 4-bit behavioral ALU with A/B invert, V and Z ----
// control = {A_invert, B_invert, Op[1:0]}
// 0000 AND, 0001 OR, 0010 ADD, 0011 XOR, 1100 NOR, 1101 NAND, 0110 SUB
module alu4 (output reg [3:0] Y, output reg V, output Z, input [3:0] A, B, input [3:0] ctrl);
  wire [3:0] Ae = A ^ {4{ctrl[3]}};
  wire [3:0] Be = B ^ {4{ctrl[2]}};
  always @(*) begin
    V = 1'b0;                                        // V = 0 for logic operations
    case (ctrl[1:0])
      2'b00: Y = Ae & Be;
      2'b01: Y = Ae | Be;
      2'b10: begin
               Y = Ae + Be + ctrl[2];                // SUB: A + ~B + 1
               V = (~(Ae[3] ^ Be[3])) & (Ae[3] ^ Y[3]);
             end
      2'b11: Y = Ae ^ Be;
    endcase
  end
  assign Z = ~|Y;                                    // reduction NOR
endmodule

// ---- Lab 6 Task 2: addition overflow in three styles ----
module v_add_gate (output V, input a3, b3, s3);
  wire same, diff;
  xnor (same, a3, b3);
  xor  (diff, a3, s3);
  and  (V, same, diff);
endmodule
module v_add_dataflow (output V, input a3, b3, s3);
  assign V = (~(a3 ^ b3)) & (a3 ^ s3);
endmodule
module v_add_behav (output reg V, input a3, b3, s3);
  always @(*) if (a3 == b3 && s3 != a3) V = 1; else V = 0;
endmodule

// ---- Lab 8: 4-bit shift register (shifts right, serial in at MSB) ----
module shift_reg4 (output reg [3:0] Q, input SI, clk, rst);
  always @(posedge clk)
    if (rst) Q <= 4'b0000;
    else     Q <= {SI, Q[3:1]};      // Q3 <- SI, Q2 <- Q3, ...; serial out = Q[0]
endmodule

// ---- Lab 8: 32-bit register, sync active-high reset has priority over enable ----
module reg32 (output reg [31:0] Q, input [31:0] D, input clk, rst, en);
  always @(posedge clk)
    if (rst)     Q <= 32'd0;
    else if (en) Q <= D;
endmodule
