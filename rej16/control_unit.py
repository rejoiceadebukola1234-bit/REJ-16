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

    def __init__(self):
        self.reset()

    def reset(self):
        self.state = CPU_STATES["READY"]
        self.instruction_count = 0
        self.last_error = None

    def start(self):
        if self.state == CPU_STATES["FAULT"]:
            raise RuntimeError(
                "Cannot start a CPU in the FAULT state."
            )

        self.state = CPU_STATES["RUNNING"]

    def halt(self):
        self.state = CPU_STATES["HALTED"]

    def fault(self, error=None):
        self.state = CPU_STATES["FAULT"]
        self.last_error = str(error) if error is not None else None

    def is_halted(self):
        return self.state == CPU_STATES["HALTED"]

    def is_faulted(self):
        return self.state == CPU_STATES["FAULT"]

    def is_running(self):
        return self.state == CPU_STATES["RUNNING"]

    def update_alu_flags(self, registers, alu):
        flags = 0

        if alu.zero:
            flags |= FLAG_Z
        if alu.carry:
            flags |= FLAG_C
        if alu.negative:
            flags |= FLAG_N
        if alu.overflow:
            flags |= FLAG_V

        registers.write_special("FLAGS", flags)

    def evaluate_condition(self, condition, registers):
        flags = registers.read_special("FLAGS")

        condition = condition.upper()

        if condition == "JMP":
            return True

        if condition == "JZ":
            return bool(flags & FLAG_Z)

        if condition == "JNZ":
            return not bool(flags & FLAG_Z)

        if condition == "JC":
            return bool(flags & FLAG_C)

        if condition == "JNC":
            return not bool(flags & FLAG_C)

        raise ValueError(
            f"Unknown branch condition: {condition}"
        )

    def snapshot(self):
        return {
            "state": self.state,
            "instruction_count": self.instruction_count,
            "last_error": self.last_error,
        }