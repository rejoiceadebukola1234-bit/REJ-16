"""Control unit for the REJ-16 processor."""

from .constants import (
    CPU_STATES,
    FLAG_Z,
    FLAG_C,
    FLAG_N,
    FLAG_V,
)


class ControlUnit:
    """REJ-16 central control unit."""

    def __init__(self, registers=None):
        self.registers = registers
        self.reset()

    def reset(self):
        self.state = CPU_STATES["READY"]
        self.instruction_count = 0
        self.last_error = None

    def start(self):
        if self.is_faulted():
            raise RuntimeError(
                "Cannot start a processor in the FAULT state."
            )

        if self.is_halted():
            raise RuntimeError(
                "Cannot start a halted processor."
            )

        self.state = CPU_STATES["RUNNING"]

    def halt(self):
        self.state = CPU_STATES["HALTED"]

    def fault(self, error=None):
        self.state = CPU_STATES["FAULT"]
        self.last_error = (
            str(error) if error is not None else None
        )

    def is_halted(self):
        return self.state == CPU_STATES["HALTED"]

    def is_faulted(self):
        return self.state == CPU_STATES["FAULT"]

    def is_running(self):
        return self.state == CPU_STATES["RUNNING"]

    def update_alu_flags(
        self,
        zero=False,
        carry=False,
        negative=False,
        overflow=False,
    ):
        if self.registers is None:
            raise RuntimeError(
                "Control unit has no connected register file."
            )

        flags = 0

        if zero:
            flags |= FLAG_Z

        if carry:
            flags |= FLAG_C

        if negative:
            flags |= FLAG_N

        if overflow:
            flags |= FLAG_V

        self.registers.write_special("FLAGS", flags)

        return flags

    def evaluate_condition(self, condition):
        if self.registers is None:
            raise RuntimeError(
                "Control unit has no connected register file."
            )

        flags = self.registers.read_special("FLAGS")
        condition = condition.upper()

        conditions = {
            "JMP": True,
            "JZ": bool(flags & FLAG_Z),
            "JNZ": not bool(flags & FLAG_Z),
            "JC": bool(flags & FLAG_C),
            "JNC": not bool(flags & FLAG_C),
        }

        if condition not in conditions:
            raise ValueError(
                f"Unknown branch condition: {condition}"
            )

        return conditions[condition]

    def snapshot(self):
        return {
            "state": self.state,
            "instruction_count": self.instruction_count,
            "last_error": self.last_error,
        }