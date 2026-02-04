import unittest
from tkinter import Tk
from simulator import CPU, MIPSSimulatorApp

class TestCPU(unittest.TestCase):
    def setUp(self):
        self.cpu = CPU()

    def test_register_initialization(self):
        for reg in self.cpu.registers:
            self.assertEqual(reg, 0)

    def test_load_program(self):
        program = [
            "main:",
            "addi $t0, $zero, 5",
            "addi $t1, $zero, 10",
            "add $t2, $t0, $t1",
            "j end",
            "end:",
        ]
        self.cpu.load_program(program)
        self.assertEqual(self.cpu.instructions[0], "addi $t0, $zero, 5")
        self.assertEqual(self.cpu.labels["main"], 0)
        self.assertEqual(self.cpu.labels["end"], 4)

    def test_add_instruction(self):
        self.cpu.registers[8] = 5  # $t0
        self.cpu.registers[9] = 10  # $t1
        self.cpu.execute_instruction("add $t2, $t0, $t1")
        self.assertEqual(self.cpu.registers[10], 15)

    def test_beq_instruction(self):
        program = [
            "beq $t0, $t1, equal",
            "addi $t2, $zero, 1",
            "equal:",
            "addi $t2, $zero, 2",
        ]
        self.cpu.load_program(program)
        self.cpu.registers[8] = 5
        self.cpu.registers[9] = 5 
        self.cpu.step()
        self.assertEqual(self.cpu.pc, 2)

    def test_memory_operations(self):
        self.cpu.registers[8] = 100
        self.cpu.registers[9] = 5
        self.cpu.data_memory[105] = 20
        self.cpu.execute_instruction("sw $t1, 5($t0)")
        self.assertEqual(self.cpu.data_memory[105], 5)
        self.cpu.execute_instruction("lw $t2, 5($t0)")
        self.assertEqual(self.cpu.registers[10], 5)

    def test_machine_code_conversion(self):
        instruction = "add $t2, $t0, $t1"
        machine_code = self.cpu.convert_to_machine_code(instruction)
        expected = "00000001000010010101000000100000"
        self.assertEqual(machine_code, expected)

    def test_program_completion(self):
        program = [
            "addi $t0, $zero, 5",
            "addi $t1, $zero, 10",
            "add $t2, $t0, $t1",
        ]
        self.cpu.load_program(program)
        while self.cpu.step():
            pass
        self.assertTrue(self.cpu.executed)
        self.assertEqual(self.cpu.registers[10], 15)

class TestMIPSSimulatorApp(unittest.TestCase):
    def setUp(self):
        self.root = Tk()
        self.app = MIPSSimulatorApp(self.root)

    def test_gui_initialization(self):
        self.assertIsNotNone(self.app.assembly_text)
        self.assertIsNotNone(self.app.instruction_memory_text)
        self.assertIsNotNone(self.app.data_memory_text)
        self.assertIsNotNone(self.app.machine_code_text)
        self.assertIsNotNone(self.app.rf_text)

    def tearDown(self):
        self.root.destroy()

if __name__ == "__main__":
    unittest.main()
