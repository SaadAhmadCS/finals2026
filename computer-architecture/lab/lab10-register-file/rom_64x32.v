`timescale 1ns/1ps
// Lab 9 Task 2: 64 x 32 instruction ROM loaded with $readmemh
module ROM_64x32 (
  output [31:0] data,
  input  [5:0]  addr
);
  reg [31:0] mem [0:63];
  integer i;
  initial begin
    for (i = 0; i < 64; i = i + 1) mem[i] = 32'h00000000; // unused words read 0
    $readmemh("rom_init.hex", mem);                         // then load the program
  end
  assign data = mem[addr];
endmodule
