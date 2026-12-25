
"""REJ-16 processor package."""

from .cpu import CPU
from .registers import RegisterFile
from .memory import Memory
from .alu import ALU
from .decoder import InstructionDecoder
from .control_unit import ControlUnit

__version__ = "0.1.0"

__all__ = [
    "CPU",
    "RegisterFile",
    "Memory",
    "ALU",
    "InstructionDecoder",
    "ControlUnit",
]
