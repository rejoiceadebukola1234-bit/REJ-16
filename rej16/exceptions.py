"""
REJ-16 Processor
Exception Management System

Defines structured processor exceptions.
"""

class REJ16Exception(Exception):
"""Base exception for all REJ-16 processor errors."""

def __init__(self, message="REJ-16 processor error"):
    self.message = message
    super().__init__(message)

class IllegalInstructionError(REJ16Exception):
"""Raised when the CPU encounters an invalid instruction."""

def __init__(self, message="Illegal instruction"):
    super().__init__(message)

class DivisionByZeroError(REJ16Exception):
"""Raised when a division operation attempts division by zero."""

def __init__(self, message="Division by zero"):
    super().__init__(message)

class StackOverflowError(REJ16Exception):
"""Raised when a stack operation exceeds stack boundaries."""

def __init__(self, message="Stack overflow"):
    super().__init__(message)

class StackUnderflowError(REJ16Exception):
"""Raised when a stack operation attempts to read an empty stack."""

def __init__(self, message="Stack underflow"):
    super().__init__(message)

class ExecutionError(REJ16Exception):
"""Raised when an instruction cannot execute correctly."""

def __init__(self, message="Instruction execution failed"):
    super().__init__(message)

class ProgramLoadError(REJ16Exception):
"""Raised when a program cannot be loaded."""

def __init__(self, message="Program loading failed"):
    super().__init__(message)

class InvalidRegisterError(REJ16Exception):
"""Raised when an invalid register is accessed."""

def __init__(self, message="Invalid register"):
    super().__init__(message)

class ProcessorHaltedError(REJ16Exception):
"""Raised when execution is requested after HALT."""

def __init__(self, message="Processor is halted"):
    super().__init__(message)

class ProcessorFaultError(REJ16Exception):
"""Raised when the processor enters a fault state."""

def __init__(self, message="Processor is in a fault state"):
    super().__init__(message)