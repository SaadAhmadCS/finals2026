# demo.asm - main project demo for the single-cycle MIPS processor
# Uses all 20 implemented instructions:
#   add sub and or nor slt sll srl jr  addi andi ori slti lui lw sw beq bne  j jal
#
# 1. store the array {7, -2, 15, 3, 10, 1} at Mem[0..20]
# 2. jal sum   -> $v0 = 34, saved to Mem[64]
# 3. jal sort  -> bubble sort, array becomes {-2, 1, 3, 7, 10, 15}
# 4. range = max - min = 15 - (-2) = 17, saved to Mem[68]
# 5. logic / shift / lui tests, result 0x12345678 saved to Mem[72]
# 6. halt: beq $zero, $zero, -1 (the PC stays on the same address)

main:   addi $s0, $zero, 0          # $s0 = base address of the array
        addi $t0, $zero, 7
        sw   $t0, 0($s0)
        addi $t0, $zero, -2
        sw   $t0, 4($s0)
        addi $t0, $zero, 15
        sw   $t0, 8($s0)
        addi $t0, $zero, 3
        sw   $t0, 12($s0)
        addi $t0, $zero, 10
        sw   $t0, 16($s0)
        addi $t0, $zero, 1
        sw   $t0, 20($s0)
        addi $s1, $zero, 6          # $s1 = n = 6
        jal  sum                    # $v0 = 7 - 2 + 15 + 3 + 10 + 1 = 34
        sw   $v0, 64($zero)         # Mem[64] = 34
        jal  sort                   # sort the array in place
        lw   $s2, 0($s0)            # min = -2
        lw   $s3, 20($s0)           # max = 15
        sub  $s4, $s3, $s2          # range = 17
        sw   $s4, 68($zero)         # Mem[68] = 17
        lui  $t1, 0x1234            # $t1 = 0x12340000
        ori  $t1, $t1, 0x5678       # $t1 = 0x12345678
        andi $t2, $t1, 0x00FF       # $t2 = 0x78
        sll  $t3, $t2, 4            # $t3 = 0x780
        srl  $t4, $t1, 16           # $t4 = 0x1234
        or   $s5, $t2, $t3          # $s5 = 0x7F8
        nor  $t5, $zero, $zero      # $t5 = 0xFFFFFFFF (-1)
        and  $s6, $t1, $t5          # $s6 = 0x12345678
        slti $t6, $t5, 0            # -1 < 0  -> $t6 = 1
        slti $t7, $s4, 10           # 17 < 10 -> $t7 = 0
        sw   $s6, 72($zero)         # Mem[72] = 0x12345678
done:   beq  $zero, $zero, done     # halt

# ---- int sum(array at $s0, n in $s1): returns $v0 ----
sum:    add  $v0, $zero, $zero      # total = 0
        add  $t0, $zero, $zero      # i = 0
        add  $t1, $s0, $zero        # p = &a[0]
sumlp:  lw   $t2, 0($t1)            # a[i]
        add  $v0, $v0, $t2          # total += a[i]
        addi $t1, $t1, 4            # p++
        addi $t0, $t0, 1            # i++
        bne  $t0, $s1, sumlp        # loop while i != n
        jr   $ra                    # return

# ---- void sort(array at $s0, n in $s1): bubble sort, ascending ----
sort:   addi $t0, $s1, -1           # i = n - 1 (compares in this pass)
outer:  beq  $t0, $zero, sortret    # no compares left -> done
        add  $t1, $zero, $zero      # j = 0
        add  $t2, $s0, $zero        # p = &a[0]
inner:  slt  $t3, $t1, $t0          # j < i ?
        beq  $t3, $zero, nextps     # no -> end of this pass
        lw   $t4, 0($t2)            # a[j]
        lw   $t5, 4($t2)            # a[j+1]
        slt  $t6, $t5, $t4          # a[j+1] < a[j] ?
        beq  $t6, $zero, noswap
        sw   $t5, 0($t2)            # swap
        sw   $t4, 4($t2)
noswap: addi $t1, $t1, 1            # j++
        addi $t2, $t2, 4            # p++
        j    inner
nextps: addi $t0, $t0, -1           # i--
        j    outer
sortret: jr  $ra
