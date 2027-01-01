ENTRY(_start)
SECTIONS {
  . = 0x00010000;
  .text : { KEEP(*(.text.boot)) *(.text*) }
  .rodata : { *(.rodata*) }
  .data : { *(.data*) }
  . = ALIGN(16);
  _bss_start = .;
  .bss : { *(.bss*) *(COMMON) }
  . = ALIGN(16); _bss_end = .;
  . += 0x10000; _stack_top = .;
  ASSERT(_stack_top < 0x00e00000, "kernel overlaps read-only legacy saves")
}
