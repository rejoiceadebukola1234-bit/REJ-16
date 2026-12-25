"""Exception definitions for the REJ-16 processor."""


class REJ16Error(Exception):
    """Base exception for all REJ-16 processor errors."""


class InvalidInstructionError(REJ16Error):
    """Raised when an invalid instruction is encountered."""


class InvalidRegisterError(REJ16Error):
    """Raised when an invalid register is accessed."""


class InvalidMemoryAccessError(REJ16Error):
    """Raised when an invalid memory access occurs."""


class StackError(REJ16Error):
    """Raised when a stack operation fails."""


class DivisionByZeroError(REJ16Error):
    """Raised when division by zero occurs."""


class CPUHaltedError(REJ16Error):
    """Raised when execution is attempted on a halted CPU."""


class CPUFaultError(REJ16Error):
    """Raised when the CPU enters a fault state."""