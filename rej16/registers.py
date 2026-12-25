
"""Register management for the REJ-16 processor."""


class RegisterFile:
    """Manages all REJ-16 CPU registers."""

    WORD_MASK = 0xFFFF
    FLAGS_MASK = 0x000F

    GENERAL_REGISTER_COUNT = 8

    SPECIAL_REGISTERS = (
        "PC",
        "SP",
        "IR",
        "FLAGS",
        "MAR",
        "MDR",
    )

    def __init__(self):
        self.general = [0] * self.GENERAL_REGISTER_COUNT

        self.special = {
            "PC": 0x0200,
            "SP": 0xFF00,
            "IR": 0,
            "FLAGS": 0,
            "MAR": 0,
            "MDR": 0,
        }

        self.reset()

    def reset(self):
        """Reset all processor registers."""
        self.general = [0] * self.GENERAL_REGISTER_COUNT

        self.special = {
            "PC": 0x0200,
            "SP": 0xFF00,
            "IR": 0,
            "FLAGS": 0,
            "MAR": 0,
            "MDR": 0,
        }

    def _register_index(self, register):
        """Convert a register name or index into an index."""
        if isinstance(register, int):
            index = register

        elif isinstance(register, str):
            name = register.upper()

            if not name.startswith("R") or not name[1:].isdigit():
                raise ValueError(
                    f"Invalid general-purpose register: {register}"
                )

            index = int(name[1:])

        else:
            raise TypeError("Register must be a name or integer.")

        if not 0 <= index < self.GENERAL_REGISTER_COUNT:
            raise ValueError(f"Invalid register index: {index}")

        return index

    def read(self, register):
        """Read a general-purpose register."""
        index = self._register_index(register)
        return self.general[index]

    def write(self, register, value):
        """Write a value to a general-purpose register."""
        index = self._register_index(register)

        if not isinstance(value, int):
            raise TypeError("Register value must be an integer.")

        self.general[index] = value & self.WORD_MASK

    def read_special(self, register):
        """Read a special-purpose register."""
        name = str(register).upper()

        if name not in self.SPECIAL_REGISTERS:
            raise ValueError(
                f"Unknown special register: {register}"
            )

        return self.special[name]

    def write_special(self, register, value):
        """Write a value to a special-purpose register."""
        name = str(register).upper()

        if name not in self.SPECIAL_REGISTERS:
            raise ValueError(
                f"Unknown special register: {register}"
            )

        if not isinstance(value, int):
            raise TypeError("Register value must be an integer.")

        if name == "FLAGS":
            self.special[name] = value & self.FLAGS_MASK
        else:
            self.special[name] = value & self.WORD_MASK

    def get_flag(self, flag):
        """Check whether a processor flag is set."""
        if not isinstance(flag, int) or flag not in (
            0x01, 0x02, 0x04, 0x08
        ):
            raise ValueError("Invalid processor flag.")

        return bool(self.special["FLAGS"] & flag)

    def set_flag(self, flag, enabled=True):
        """Set or clear an individual processor flag."""
        if not isinstance(flag, int) or flag not in (
            0x01, 0x02, 0x04, 0x08
        ):
            raise ValueError("Invalid processor flag.")

        flags = self.special["FLAGS"]

        if enabled:
            flags |= flag
        else:
            flags &= ~flag

        self.special["FLAGS"] = flags & self.FLAGS_MASK

    def clear_flags(self):
        """Clear all processor flags."""
        self.special["FLAGS"] = 0

    def dump(self):
        """Return a readable snapshot of all registers."""
        result = {}

        for index, value in enumerate(self.general):
            result[f"R{index}"] = value

        for name, value in self.special.items():
            result[name] = value

        return result

    def __repr__(self):
        return f"RegisterFile({self.dump()})"
