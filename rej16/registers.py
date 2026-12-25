"""
REJ-16 Processor
Register Management Unit

Manages:

- Eight general-purpose registers
- Six special-purpose registers
- Four processor status flags
  """

from .constants import (
GENERAL_REGISTER_COUNT,
REGISTER_NAMES,
RESET_PC,
RESET_SP,
RESET_REGISTER_VALUE,
RESET_FLAGS_VALUE,
WORD_MASK,
FLAGS_MASK,
FLAG_Z,
FLAG_C,
FLAG_N,
FLAG_V,
)

class RegisterFile:
"""Manages all REJ-16 CPU registers."""

def __init__(self):
    self.general = {}
    self.special = {}
    self.reset()

# ======================================
# RESET
# ======================================

def reset(self):
    """Initialize all processor registers."""

    self.general = {
        name: RESET_REGISTER_VALUE
        for name in REGISTER_NAMES
    }

    self.special = {
        "PC": RESET_PC,
        "SP": RESET_SP,
        "IR": RESET_REGISTER_VALUE,
        "FLAGS": RESET_FLAGS_VALUE,
        "MAR": RESET_REGISTER_VALUE,
        "MDR": RESET_REGISTER_VALUE,
    }

# ======================================
# GENERAL-PURPOSE REGISTERS
# ======================================

def read(self, name: str) -> int:
    """Read a general-purpose register."""

    name = name.upper()

    if name not in self.general:
        raise ValueError(
            f"Unknown general-purpose register: {name}"
        )

    return self.general[name]

def write(self, name: str, value: int):
    """Write a value to a general-purpose register."""

    name = name.upper()

    if name not in self.general:
        raise ValueError(
            f"Unknown general-purpose register: {name}"
        )

    self.general[name] = value & WORD_MASK

# ======================================
# SPECIAL-PURPOSE REGISTERS
# ======================================

def read_special(self, name: str) -> int:
    """Read a special-purpose register."""

    name = name.upper()

    if name not in self.special:
        raise ValueError(
            f"Unknown special register: {name}"
        )

    return self.special[name]

def write_special(self, name: str, value: int):
    """Write a special-purpose register."""

    name = name.upper()

    if name not in self.special:
        raise ValueError(
            f"Unknown special register: {name}"
        )

    if name == "FLAGS":
        self.special[name] = value & FLAGS_MASK
    else:
        self.special[name] = value & WORD_MASK

# ======================================
# FLAGS
# ======================================

def get_flag(self, flag: int) -> bool:
    """Check whether a processor flag is set."""

    if flag not in (FLAG_Z, FLAG_C, FLAG_N, FLAG_V):
        raise ValueError("Invalid REJ-16 flag.")

    return bool(
        self.special["FLAGS"] & flag
    )

def set_flag(self, flag: int, state: bool):
    """Set or clear a processor flag."""

    if flag not in (FLAG_Z, FLAG_C, FLAG_N, FLAG_V):
        raise ValueError("Invalid REJ-16 flag.")

    flags = self.special["FLAGS"]

    if state:
        flags |= flag
    else:
        flags &= ~flag

    self.special["FLAGS"] = flags & FLAGS_MASK

def update_flags(
    self,
    zero: bool = None,
    carry: bool = None,
    negative: bool = None,
    overflow: bool = None,
):
    """Update selected processor flags."""

    updates = (
        (FLAG_Z, zero),
        (FLAG_C, carry),
        (FLAG_N, negative),
        (FLAG_V, overflow),
    )

    for flag, state in updates:
        if state is not None:
            self.set_flag(flag, state)

def clear_flags(self):
    """Clear all processor status flags."""

    self.special["FLAGS"] = 0

# ======================================
# REGISTER INSPECTION
# ======================================

def dump(self) -> dict:
    """Return a snapshot of all registers."""

    return {
        "general": self.general.copy(),
        "special": self.special.copy(),
    }

def __repr__(self):
    return (
        f"REJ-16 Registers("
        f"PC={self.special['PC']:04X}, "
        f"SP={self.special['SP']:04X}, "
        f"FLAGS={self.special['FLAGS']:X})"
    )