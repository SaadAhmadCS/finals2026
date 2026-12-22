`timescale 1ns/1ps
// instruction_memory.v - 256 x 32-bit instruction ROM (1 KB).
// The program is loaded from a hex file (one 32-bit word per line) with $readmemh.
// The PC is a byte address, so the word index is addr[9:2] (instructions are 4 bytes).
// Empty words are 0x00000000 = sll $0,$0,0, which is a NOP.
module InstructionMemory #(parameter MEMFILE = "program.mem") (
  output [31:0] Instr,
  input  [31:0] Addr
);
  reg [31:0] mem [0:255];
  integer i;
  initial begin
    for (i = 0; i < 256; i = i + 1) mem[i] = 32'h0000_0000;
    $readmemh(MEMFILE, mem);
  end
  assign Instr = mem[Addr[9:2]];          // combinational (asynchronous) read
endmodule
