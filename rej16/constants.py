
"""Constants and definitions for the REJ-16 processor."""

# ============================================================
# PROCESSOR CONFIGURATION
# ============================================================

ARCHITECTURE_NAME = "REJ-16"
ARCHITECTURE_VERSION = "0.1.0"

WORD_BITS = 16
WORD_SIZE = 2
WORD_MASK = 0xFFFF

BYTE_BITS = 8
BYTE_MASK = 0xFF

ADDRESS_BITS = 16
ADDRESS_SPACE_SIZE = 1 << ADDRESS_BITS
MEMORY_SIZE = ADDRESS_SPACE_SIZE

RESET_PC = 0x0200

# ============================================================
# MEMORY MAP
# ============================================================

PROGRAM_START = 0x0200
PROGRAM_END = 0xEFFF

STACK_START = 0xF000
STACK_END = 0xFF00

MEMORY_START = 0x0000
MEMORY_END = 0xFFFF

# ============================================================
# GENERAL-PURPOSE REGISTERS
# ============================================================

GENERAL_REGISTER_COUNT = 8

REGISTER_NAMES = (
    "R0", "R1", "R2", "R3",
    "R4", "R5", "R6", "R7",
)

SPECIAL_REGISTER_NAMES = (
    "PC", "SP", "IR", "FLAGS", "MAR", "MDR",
)

REGISTER_MAP = {
    name: index
    for index, name in enumerate(REGISTER_NAMES)
}

# ============================================================
# PROCESSOR FLAGS
# ============================================================

FLAG_Z = 0b0001
FLAG_C = 0b0010
FLAG_N = 0b0100
FLAG_V = 0b1000

FLAGS_MASK = 0b1111

FLAG_NAMES = {
    "Z": FLAG_Z,
    "C": FLAG_C,
    "N": FLAG_N,
    "V": FLAG_V,
}

# ============================================================
# INSTRUCTION OPCODES
# ============================================================

OPCODES = {
    "SYSTEM": 0x0,
    "MOV": 0x1,
    "MOVI": 0x2,
    "ALU": 0x3,
    "UNARY": 0x4,
    "LOAD": 0x5,
    "STORE": 0x6,
    "BRANCH": 0x7,
    "STACK": 0x9,
}

OPCODE_MASK = 0xF000
OPCODE_SHIFT = 12

SUBOPCODE_MASK = 0x0F00
SUBOPCODE_SHIFT = 8

# ============================================================
# SYSTEM INSTRUCTIONS
# ============================================================

SYSTEM_SUBOPCODES = {
    "NOP": 0x0,
    "HALT": 0x1,
    "RET": 0x2,
}

# ============================================================
# ALU INSTRUCTIONS
# ============================================================

ALU_SUBOPCODES = {
    "ADD": 0x0,
    "SUB": 0x1,
    "MUL": 0x2,
    "DIV": 0x3,
    "AND": 0x4,
    "OR": 0x5,
    "XOR": 0x6,
    "CMP": 0x7,
}

# ============================================================
# UNARY INSTRUCTIONS
# ============================================================

UNARY_SUBOPCODES = {
    "INC": 0x0,
    "DEC": 0x1,
    "NOT": 0x2,
    "SHL": 0x3,
    "SHR": 0x4,
}

# ============================================================
# BRANCH INSTRUCTIONS
# ============================================================

BRANCH_SUBOPCODES = {
    "JMP": 0x0,
    "JZ": 0x1,
    "JNZ": 0x2,
    "JC": 0x3,
    "JNC": 0x4,
    "CALL": 0x5,
}

# ============================================================
# STACK INSTRUCTIONS
# ============================================================

STACK_SUBOPCODES = {
    "PUSH": 0x0,
    "POP": 0x1,
}

# ============================================================
# ADDRESSING MODES
# ============================================================

ADDRESSING_MODES = {
    "REGISTER_INDIRECT": 0b00,
    "ABSOLUTE": 0b01,
}

# ============================================================
# PROCESSOR STATES
# ============================================================

CPU_STATES = {
    "READY": "READY",
    "RUNNING": "RUNNING",
    "HALTED": "HALTED",
    "FAULT": "FAULT",
}

# ============================================================
# INSTRUCTION FORMATS
# ============================================================

INSTRUCTION_LENGTHS = {
    "NOP": 1,
    "HALT": 1,
    "RET": 1,
    "MOV": 1,
    "MOVI": 2,
    "ADD": 1,
    "SUB": 1,
    "MUL": 1,
    "DIV": 1,
    "AND": 1,
    "OR": 1,
    "XOR": 1,
    "CMP": 1,
    "INC": 1,
    "DEC": 1,
    "NOT": 1,
    "SHL": 1,
    "SHR": 1,
    "LOAD": 1,
    "STORE": 1,
    "JMP": 2,
    "JZ": 2,
    "JNZ": 2,
    "JC": 2,
    "JNC": 2,
    "CALL": 2,
    "PUSH": 1,
    "POP": 1,
}

# ============================================================
# HELPER FUNCTIONS
# ============================================================

def to_signed(value, bits=16):
    """Convert an unsigned integer into a signed integer."""
    if not isinstance(value, int):
        raise TypeError("Value must be an integer.")

    if not isinstance(bits, int) or bits <= 0:
        raise ValueError("Bit width must be a positive integer.")

    mask = (1 << bits) - 1
    value &= mask

    sign_bit = 1 << (bits - 1)

    if value & sign_bit:
        return value - (1 << bits)

    return value


def to_unsigned(value, bits=16):
    """Convert an integer into an unsigned value of a given width."""
    if not isinstance(value, int):
        raise TypeError("Value must be an integer.")

    if not isinstance(bits, int) or bits <= 0:
        raise ValueError("Bit width must be a positive integer.")

    return value & ((1 << bits) - 1)


def is_word_aligned(address):
    """Check whether an address is aligned to a 16-bit word."""
    return isinstance(address, int) and address % WORD_SIZE == 0


def validate_address(address):
    """Check whether an address belongs to REJ-16 memory."""
    return (
        isinstance(address, int)
        and MEMORY_START <= address <= MEMORY_END
    )
