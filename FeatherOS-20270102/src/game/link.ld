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
    .data : { *(.data*) *(.data.*) } > EWRAM
    /DISCARD/ : { *(.comment) *(.ARM.attributes) *(.eh_frame) }
}
/* An initialised static would otherwise be an orphan section that ld parks in
   ROM, and the first store to it faults the runtime. Keep the game free of
   .data: use zeroed statics and a separate "ready" flag instead. */
ASSERT(SIZEOF(.data) == 0, "game code must not define initialised statics")
ASSERT(SIZEOF(.entry) >= 0xc0, "GBA header must reserve 192 bytes")
/* Reserve space for future cartridge state. The stack lives in IWRAM. */
ASSERT(__bss_end <= ORIGIN(EWRAM) + LENGTH(EWRAM) - 8192, "game must leave at least 8 KiB of EWRAM free")
