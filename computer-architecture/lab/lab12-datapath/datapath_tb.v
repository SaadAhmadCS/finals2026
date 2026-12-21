`timescale 1ns/1ps
// Lab 12 Tasks 3-4: the test bench is the control unit (values from Table 1).
module Datapath_tb;
  reg clk = 0, rst;
  reg RegDst, ALUSrc, MemtoReg, RegWrite, MemRead, MemWrite, Branch, Jump;
  reg [1:0] ALUOp;
  wire [31:0] PC, Instr, ALUResult, WriteData;
  wire Zero;
  integer cycle;
  Datapath dp (.PC(PC), .Instr(Instr), .ALUResult(ALUResult), .WriteData(WriteData), .Zero(Zero),
               .clk(clk), .rst(rst), .RegDst(RegDst), .ALUSrc(ALUSrc), .MemtoReg(MemtoReg),
               .RegWrite(RegWrite), .MemRead(MemRead), .MemWrite(MemWrite), .Branch(Branch),
               .Jump(Jump), .ALUOp(ALUOp));
  always #10 clk = ~clk;

  // {RegDst,ALUSrc,MemtoReg,RegWrite,MemRead,MemWrite,Branch,ALUOp}  (X written as 0)
  task set(input [8:0] c);
    {RegDst, ALUSrc, MemtoReg, RegWrite, MemRead, MemWrite, Branch, ALUOp} = c;
  endtask
  localparam RTYPE = 9'b1_0_0_1_0_0_0_10,
             ADDI  = 9'b0_1_0_1_0_0_0_00,
             LW    = 9'b0_1_1_1_1_0_0_00,
             SW    = 9'b0_1_0_0_0_1_0_00,
             BEQ   = 9'b0_0_0_0_0_0_1_01;

  // the test bench decodes the opcode only to pick the row of Table 1 (Lab 13 replaces this)
  always @(*) begin
    Jump = 0;
    case (Instr[31:26])
      6'b000000: set(RTYPE);
      6'b001000: set(ADDI);
      6'b100011: set(LW);
      6'b101011: set(SW);
      6'b000100: set(BEQ);
      default:   set(9'b0);
    endcase
  end

  initial begin
    rst = 1;
    @(negedge clk) rst = 0;                    // release reset at a falling edge
    for (cycle = 0; cycle < 12; cycle = cycle + 1) begin
      #1 $display("PC=%h instr=%h ALUResult=%0d WriteData=%0d Zero=%b",
                  PC, Instr, $signed(ALUResult), $signed(WriteData), Zero);
      @(negedge clk);
    end
    $display("Mem[4] = %0d  $t7 = %0d  (both should be 15)", dp.dmem.mem[1], dp.rf.regs[15]);
    $display("$s0 = %0d (0: index 10 skipped by taken beq)  $s1 = %0d (7: second beq not taken)",
             dp.rf.regs[16], dp.rf.regs[17]);
    $finish;
  end
endmodule
