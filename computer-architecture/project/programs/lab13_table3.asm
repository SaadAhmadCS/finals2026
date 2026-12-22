# lab13_table3.asm - the 19-instruction test program of the Lab 13 manual (Task 3).
# Machine code is identical to the manual's program.mem. Expected results = Table 3.
        addi $t0, $zero, 5          # 0x00  $t0 = 5
        addi $t1, $zero, 10         # 0x04  $t1 = 10
        add  $t2, $t0, $t1          # 0x08  $t2 = 15
        sub  $t3, $t1, $t0          # 0x0C  $t3 = 5
        and  $t4, $t0, $t1          # 0x10  $t4 = 0
        or   $t5, $t0, $t1          # 0x14  $t5 = 15
        slt  $t6, $t0, $t1          # 0x18  $t6 = 1
        sw   $t2, 4($zero)          # 0x1C  Mem[4] = 15
        lw   $t7, 4($zero)          # 0x20  $t7 = 15
        beq  $t7, $t2, 1            # 0x24  taken -> 0x2C
        addi $s0, $zero, 99         # 0x28  skipped
        beq  $t0, $t1, 1            # 0x2C  not taken
        addi $s1, $zero, 7          # 0x30  $s1 = 7
        addi $s2, $t0, -8           # 0x34  $s2 = -3
        slt  $s3, $s2, $zero        # 0x38  $s3 = 1
        j    0x44                   # 0x3C  jump to 0x44
        addi $s0, $zero, 99         # 0x40  skipped
        sw   $s2, 8($zero)          # 0x44  Mem[8] = -3
        beq  $zero, $zero, -1       # 0x48  halt
