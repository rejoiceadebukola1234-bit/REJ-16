"""Exception definitions for the REJ-16 processor."""


class REJ16Exception(Exception):
    """Base exception for all REJ-16 processor errors."""


# Backward-compatible name.
REJ16Error = REJ16Exception


class InvalidInstructionError(REJ16Exception):
    """Raised when an invalid instruction is encountered."""


class InvalidRegisterError(REJ16Exception):
    """Raised when an invalid register is accessed."""


class InvalidMemoryAccessError(REJ16Exception):
    """Raised when an invalid memory access occurs."""


class StackError(REJ16Exception):
    """Raised when a stack operation fails."""


class DivisionByZeroError(REJ16Exception):
    """Raised when division by zero occurs."""


class CPUHaltedError(REJ16Exception):
    """Raised when execution is attempted on a halted CPU."""


class CPUFaultError(REJ16Exception):
    """Raised when the CPU enters a fault state."""