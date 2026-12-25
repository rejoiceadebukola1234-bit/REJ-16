"""
REJ-16 Processor
Core architectural constants.

Architecture: 16-bit
ISA Version: 1
Implementation: Python Software Simulator
"""

# ==========================================
# PROCESSOR CONFIGURATION
# ==========================================

ARCHITECTURE_NAME = "REJ-16"
ARCHITECTURE_VERSION = "1.0.0"

WORD_SIZE = 16
BYTE_SIZE = 8

WORD_MASK = 0xFFFF
BYTE_MASK = 0xFF

WORD_BYTES = 2

# ==========================================
# MEMORY CONFIGURATION
# ==========================================

MEMORY_SIZE = 0x10000  # 65,536 bytes (64 KiB)

MEMORY_START = 0x0000
MEMORY_END = 0xFFFF

SYSTEM_START = 0x0000
SYSTEM_END = 0x00FF

IVT_START = 0x0100
IVT_END = 0x01FF

PROGRAM_START = 0x0200
PROGRAM_END = 0x7FFF

DATA_START = 0x8000
DATA_END = 0xEFFF

STACK_START = 0xF000
STACK_END = 0xFEFF

RESERVED_START = 0xFF00
RESERVED_END = 0xFFFF

# ==========================================
# RESET VALUES
# ==========================================

RESET_PC = PROGRAM_START
RESET_SP = 0xFF00

RESET_REGISTER_VALUE = 0x0000
RESET_FLAGS_VALUE = 0x00

# ==========================================
# GENERAL-PURPOSE REGISTERS
# ==========================================

GENERAL_REGISTER_COUNT = 8

REGISTER_NAMES = (
    "R0",
    "R1",
    "R2",
    "R3",
    "R4",
    "R5",
    "R6",
    "R7",
)

REGISTER_INDEX = {
    name: index
    for index, name in enumerate(REGISTER_NAMES)
}

# ==========================================
# SPECIAL-PURPOSE REGISTERS
# ==========================================

SPECIAL_REGISTERS = (
    "PC",
    "SP",
    "IR",
    "FLAGS",
    "MAR",
    "MDR",
)

# ==========================================
# STATUS FLAGS
# ==========================================

FLAG_Z = 0b0001  # Zero
FLAG_C = 0b0010  # Carry
FLAG_N = 0b0100  # Negative
FLAG_V = 0b1000  # Overflow

FLAGS_MASK = 0b1111

# ==========================================
# OPCODE CONFIGURATION
# ==========================================

OPCODE_BITS = 4
OPCODE_SHIFT = 12

OPCODE_MASK = 0xF000

# Primary opcode values

OPCODE_SYSTEM = 0b0000
OPCODE_MOV = 0b0001
OPCODE_MOVI = 0b0010
OPCODE_ALU = 0b0011
OPCODE_UNARY = 0b0100
OPCODE_LOAD = 0b0101
OPCODE_STORE = 0b0110
OPCODE_BRANCH = 0b0111
OPCODE_STACK = 0b1001

# ==========================================
# PROCESSOR STATES
# ==========================================

CPU_STATE_READY = "READY"
CPU_STATE_RUNNING = "RUNNING"
CPU_STATE_HALTED = "HALTED"
CPU_STATE_FAULT = "FAULT"

# ==========================================
# ADDRESSING MODES
# ==========================================

ADDRESSING_REGISTER_INDIRECT = 0b00
ADDRESSING_ABSOLUTE = 0b01

# ==========================================
# HELPER FUNCTIONS
# ==========================================

def mask_word(value: int) -> int:
    """Restrict a value to 16 bits."""
    return value & WORD_MASK


def mask_byte(value: int) -> int:
    """Restrict a value to 8 bits."""
    return value & BYTE_MASK


def to_signed(value: int) -> int:
    """Interpret a 16-bit value as signed two's complement."""
    value &= WORD_MASK

    if value & 0x8000:
        return value - 0x10000

    return value


def is_valid_address(address: int) -> bool:
    """Check whether an address belongs to the 64 KiB address space."""
    return 0 <= address < MEMORY_SIZE