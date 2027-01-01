.syntax unified
.cpu arm7tdmi
.arm
.section .entry,"ax",%progbits
.global _start
_start:
    b reset
    /* No proprietary Nintendo logo bytes; mGBA skips BIOS logo checks. */
    .space 156,0
    .ascii "FEATHERFIELD"
    .ascii "FFLD"
    .ascii "00"
    .byte 0x96,0,0
    .space 7,0
    .byte 0,0
    .space 2,0
reset:
    ldr sp, =0x03007f00
    ldr r0, =__bss_start
    ldr r1, =__bss_end
    mov r2, #0
1:
    cmp r0, r1
    strlo r2, [r0], #4
    blo 1b
    bl game_main
2:
    b 2b
.section .note.GNU-stack,"",%progbits
