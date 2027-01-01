ENTRY(_start)
MEMORY {
    ROM (rx) : ORIGIN = 0x08000000, LENGTH = 32M
    EWRAM (rw) : ORIGIN = 0x02000000, LENGTH = 256K
}
SECTIONS {
    .entry : { KEEP(*(.entry)) } > ROM
    .text : { *(.text*) *(.rodata*) } > ROM
    .bss (NOLOAD) : {
        __bss_start = .;
        KEEP(*(.game_state))
        *(.bss*) *(COMMON)
        . = ALIGN(4);
        __bss_end = .;
    } > EWRAM
    /DISCARD/ : { *(.comment) *(.ARM.attributes) *(.eh_frame) }
}
ASSERT(SIZEOF(.entry) >= 0xc0, "GBA header must reserve 192 bytes")
