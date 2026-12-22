# sum_1_to_10.asm - Lab 13 Task 4: sum of 1..10, result stored at Mem[12]
        addi $t0, $zero, 0          # sum = 0
        addi $t1, $zero, 1          # i = 1
        addi $t2, $zero, 11         # limit = 11
loop:   beq  $t1, $t2, done         # i == 11 -> done
        add  $t0, $t0, $t1          # sum += i
        addi $t1, $t1, 1            # i++
        j    loop
done:   sw   $t0, 12($zero)         # Mem[12] = 55
halt:   beq  $zero, $zero, halt
