"""Integration tests for the REJ-16 CPU."""

import unittest

from rej16.cpu import CPU
from assembler.assembler import Assembler


class TestCPU(unittest.TestCase):

    def setUp(self):
        self.cpu = CPU()
        self.assembler = Assembler()

    def test_cpu_initialization(self):
        self.assertEqual(
            self.cpu.registers.read_special("PC"),
            0x0200
        )

    def test_movi_instruction(self):
        program = self.assembler.assemble("""
            MOVI R1, 42
            HALT
        """)

        self.cpu.load_program(program.machine_code)
        self.cpu.run()

        self.assertEqual(
            self.cpu.registers.read("R1"),
            42
        )

    def test_add_instruction(self):
        program = self.assembler.assemble("""
            MOVI R1, 10
            MOVI R2, 20
            ADD R1, R2
            HALT
        """)

        self.cpu.load_program(program.machine_code)
        self.cpu.run()

        self.assertEqual(
            self.cpu.registers.read("R1"),
            30
        )

    def test_halt_instruction(self):
        program = self.assembler.assemble("HALT")

        self.cpu.load_program(program.machine_code)
        result = self.cpu.run()

        self.assertTrue(result["halted"])


if __name__ == "__main__":
    unittest.main()