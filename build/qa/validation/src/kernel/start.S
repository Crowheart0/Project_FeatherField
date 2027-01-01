.syntax unified
.cpu arm926ej-s
.arm
.file "feather-kernel-start.S"
.section .text.boot,"ax"
.global _start
_start:
    msr cpsr_c, #0xd3
    ldr sp, =_stack_top
    ldr r0, =_bss_start
    ldr r1, =_bss_end
    mov r2, #0
1:  cmp r0, r1
    strlo r2, [r0], #4
    blo 1b
    bl kernel_main
2:  b 2b
.section .note.GNU-stack,"",%progbits
