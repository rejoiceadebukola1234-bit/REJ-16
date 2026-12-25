"""
REJ-16 Processor
Control Unit (CU)

Coordinates processor operations, execution states,
status flags, and control-flow decisions.
"""

from .constants import (
CPU_STATE_READY,
CPU_STATE_RUNNING,
CPU_STATE_HALTED,
CPU_STATE_FAULT,
FLAG_Z,
FLAG_C,
FLAG_N,
FLAG_V,
WORD_MASK,
WORD_BYTES,
)

class ControlUnit:
"""REJ-16 central control unit."""

def __init__(self, registers):
    self.registers = registers
    self.state = CPU_STATE_READY
    self.fault_reason = None
    self.instructions_executed = 0

# ======================================
# PROCESSOR STATE
# ======================================

def start(self):
    """Set the processor to running state."""

    if self.state == CPU_STATE_HALTED:
        raise RuntimeError("Cannot start a halted processor.")

    if self.state == CPU_STATE_FAULT:
        raise RuntimeError("Cannot start a faulted processor.")

    self.state = CPU_STATE_RUNNING

def halt(self):
    """Halt processor execution."""

    self.state = CPU_STATE_HALTED

def fault(self, reason):
    """Place the processor into a fault state."""

    self.state = CPU_STATE_FAULT
    self.fault_reason = str(reason)

def reset(self):
    """Reset control-unit state."""

    self.state = CPU_STATE_READY
    self.fault_reason = None
    self.instructions_executed = 0

def is_running(self):
    return self.state == CPU_STATE_RUNNING

def is_halted(self):
    return self.state == CPU_STATE_HALTED

def is_faulted(self):
    return self.state == CPU_STATE_FAULT

# ======================================
# INSTRUCTION TRACKING
# ======================================

def instruction_completed(self):
    """Record one successfully completed instruction."""

    self.instructions_executed += 1

# ======================================
# ALU FLAG MANAGEMENT
# ======================================

def update_alu_flags(self, result):
    """
    Update all four status flags using an ALU result.

    Expected result keys:
    zero, carry, negative, overflow.
    """

    required = (
        "zero",
        "carry",
        "negative",
        "overflow",
    )

    for key in required:
        if key not in result:
            raise ValueError(
                f"Missing ALU flag result: {key}"
            )

    self.registers.update_flags(
        zero=bool(result["zero"]),
        carry=bool(result["carry"]),
        negative=bool(result["negative"]),
        overflow=bool(result["overflow"]),
    )

def clear_flags(self):
    """Clear every processor status flag."""

    self.registers.clear_flags()

# ======================================
# BRANCH CONDITIONS
# ======================================

def evaluate_condition(self, condition):
    """Evaluate an REJ-16 conditional branch."""

    condition = condition.upper()

    conditions = {
        "JMP": True,
        "JZ": self.registers.get_flag(FLAG_Z),
        "JNZ": not self.registers.get_flag(FLAG_Z),
        "JC": self.registers.get_flag(FLAG_C),
        "JNC": not self.registers.get_flag(FLAG_C),
    }

    if condition not in conditions:
        raise ValueError(
            f"Unsupported branch condition: {condition}"
        )

    return conditions[condition]

# ======================================
# PROGRAM COUNTER
# ======================================

def advance_pc(self, words=1):
    """Advance PC by the number of fetched instruction words."""

    if not isinstance(words, int) or isinstance(words, bool) or words < 0:
        raise ValueError("Instruction word count must be non-negative.")

    pc = self.registers.read_special("PC")
    self.registers.write_special(
        "PC",
        (pc + words * WORD_BYTES) & WORD_MASK,
    )

def set_pc(self, address):
    """Set the program counter to a byte address."""

    if not isinstance(address, int) or isinstance(address, bool):
        raise ValueError("Program counter must be an integer.")

    if not 0 <= address <= WORD_MASK:
        raise ValueError("Program counter is outside 16-bit range.")

    if address % WORD_BYTES != 0:
        raise ValueError("Program counter must be word-aligned.")

    self.registers.write_special("PC", address)

# ======================================
# CONTROL INFORMATION
# ======================================

def status(self):
    """Return a snapshot of control-unit status."""

    return {
        "state": self.state,
        "fault_reason": self.fault_reason,
        "instructions_executed": self.instructions_executed,
        "flags": {
            "Z": self.registers.get_flag(FLAG_Z),
            "C": self.registers.get_flag(FLAG_C),
            "N": self.registers.get_flag(FLAG_N),
            "V": self.registers.get_flag(FLAG_V),
        },
    }

def __repr__(self):
    return (
        f"REJ-16 ControlUnit("
        f"state={self.state}, "
        f"instructions={self.instructions_executed})"
    )