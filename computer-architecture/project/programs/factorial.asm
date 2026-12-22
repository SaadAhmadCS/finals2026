# factorial.asm - 5! = 120 using a shift-and-add multiply subroutine (no mul instruction)
# mult: $v0 = $a0 * $a1 (unsigned), uses andi, srl, sll, bne, beq, jr
        addi $s0, $zero, 5          # n = 5
        addi $s1, $zero, 1          # fact = 1
floop:  beq  $s0, $zero, fdone
        add  $a0, $s1, $zero        # a0 = fact
        add  $a1, $s0, $zero        # a1 = n
        jal  mult
        add  $s1, $v0, $zero        # fact = fact * n
        addi $s0, $s0, -1           # n--
        j    floop
fdone:  sw   $s1, 0($zero)          # Mem[0] = 120
halt:   beq  $zero, $zero, halt

mult:   add  $v0, $zero, $zero      # product = 0
mloop:  beq  $a1, $zero, mret       # multiplier == 0 -> done
        andi $t0, $a1, 1            # lowest bit of the multiplier
        beq  $t0, $zero, mskip
        add  $v0, $v0, $a0          # add the shifted multiplicand
mskip:  sll  $a0, $a0, 1            # multiplicand << 1
        srl  $a1, $a1, 1            # multiplier >> 1
        j    mloop
mret:   jr   $ra
