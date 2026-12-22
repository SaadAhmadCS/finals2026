`timescale 1ns/1ps
// sign_extend.v - immediate extension unit.
// ZeroExt = 0: sign extension (copy bit 15 into the upper 16 bits) for addi, slti, lw, sw, beq, bne.
// ZeroExt = 1: zero extension (upper 16 bits = 0) for the logical immediates andi and ori.
module SignExtend (
  output [31:0] Out,
  input  [15:0] In,
  input         ZeroExt
);
  assign Out = ZeroExt ? {16'b0, In} : {{16{In[15]}}, In};
endmodule
