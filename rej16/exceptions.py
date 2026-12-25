"""Exception definitions for the REJ-16 processor."""


class REJ16Exception(Exception):
    """Base exception for all REJ-16 processor errors."""


REJ16Error = REJ16Exception


class InvalidInstructionError(REJ16Exception):
    """Raised when an invalid instruction is encountered."""


class InvalidRegisterError(REJ16Exception):
    """Raised when an invalid register is accessed."""


class InvalidMemoryAccessError(REJ16Exception):
    """Raised when an invalid memory access occurs."""


class StackError(REJ16Exception):
    """Base exception for stack-related errors."""


class StackOverflowError(StackError):
    """Raised when the stack exceeds its allowed boundary."""


class StackUnderflowError(StackError):
    """Raised when the stack has no available item."""


class DivisionByZeroError(REJ16Exception):
    """Raised when division by zero occurs."""


class ProcessorHaltedError(REJ16Exception):
    """Raised when execution is attempted after the processor halts."""


class ProcessorFaultError(REJ16Exception):
    """Raised when the processor enters a fault state."""


class ExecutionError(REJ16Exception):
    """Raised when instruction execution fails."""


# Backward-compatible aliases.
CPUHaltedError = ProcessorHaltedError
CPUFaultError = ProcessorFaultError