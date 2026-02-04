import tkinter as tk
from tkinter import ttk, messagebox
import re
from tkinter.scrolledtext import ScrolledText

class CPU:
    def __init__(self):
        self.registers = [0] * 32
        self.pc = 0
        self.instruction_memory = [None] * 512
        self.data_memory = [0] * 512
        self.instructions = []
        self.labels = {}
        self.executed = False

        # Register names mapping (Numara -> İsim)
        self.register_names = {
            0: 'zero', 1: 'at', 2: 'v0', 3: 'v1', 4: 'a0', 5: 'a1', 6: 'a2', 7: 'a3',
            8: 't0', 9: 't1', 10: 't2', 11: 't3', 12: 't4', 13: 't5', 14: 't6', 15: 't7',
            16: 's0', 17: 's1', 18: 's2', 19: 's3', 20: 's4', 21: 's5', 22: 's6', 23: 's7',
            24: 't8', 25: 't9', 26: 'k0', 27: 'k1', 28: 'gp', 29: 'sp', 30: 'fp', 31: 'ra'
        }

    def parse_reg(self, reg_str: str) -> int:
        """
        Girilen register stringini (örneğin: '$t6', 't6', '$14', '14', 'r1', '$r1')
        0–31 arası integer register numarasına dönüştürür.
        """
        reg_str = reg_str.strip()
        # Başı $ işareti ise onu at.
        if reg_str.startswith('$'):
            reg_str = reg_str[1:]

        # Küçük harfe çevir (T6, t6 fark etmesin)
        reg_str = reg_str.lower()

        name_to_num = {
            'zero': 0, 'at': 1, 'v0': 2, 'v1': 3,
            'a0': 4, 'a1': 5, 'a2': 6, 'a3': 7,
            't0': 8, 't1': 9, 't2': 10, 't3': 11,
            't4': 12, 't5': 13, 't6': 14, 't7': 15,
            's0': 16, 's1': 17, 's2': 18, 's3': 19,
            's4': 20, 's5': 21, 's6': 22, 's7': 23,
            't8': 24, 't9': 25, 'k0': 26, 'k1': 27,
            'gp': 28, 'sp': 29, 'fp': 30, 'ra': 31
        }

        # Eğer "r" ile başlıyorsa: r14 -> 14
        if reg_str.startswith('r'):
            r_num_str = reg_str[1:]  # 'r14' => '14'
            if r_num_str.isdigit():
                r_num = int(r_num_str)
                if 0 <= r_num <= 31:
                    return r_num
                else:
                    raise ValueError(f"Geçersiz register: r{r_num}")
            else:
                raise ValueError(f"Geçersiz register ismi: {reg_str}")

        # Sadece rakamdan oluşuyorsa -> direkt int
        if reg_str.isdigit():
            reg_num = int(reg_str)
            if 0 <= reg_num <= 31:
                return reg_num
            else:
                raise ValueError(f"Geçersiz register numarası: {reg_num}")

        # Yukarıdaki sözlükte tanımlı bir sembolik isimse
        if reg_str in name_to_num:
            return name_to_num[reg_str]

        raise ValueError(f"Bilinmeyen register: {reg_str}")

    def clean_instruction(self, instruction):
        """
        Eğer satır bir label içeriyorsa sonunda ':' varsa onu temizler.
        """
        if instruction.endswith(':'):
            instruction = instruction[:-1].strip()
        return instruction

    def load_program(self, program):
        self.reset()

        cleaned_program = []
        for i, line in enumerate(program):
            line = line.strip()
            # Eğer satır sadece label ise (ör. "label:")
            if line.endswith(':'):
                label = line[:-1].strip()
                self.labels[label] = len(cleaned_program)
                continue  # Bu satırı instructions listesine eklemiyoruz

            cleaned_line = self.clean_instruction(line)
            if cleaned_line:
                cleaned_program.append(cleaned_line)

        self.instructions = cleaned_program
        for i, inst in enumerate(self.instructions):
            self.instruction_memory[i] = inst

    def parse_instruction(self, instruction):
        """
        Komutu opcode ve argümanlara böler.
        Örn: "add t6, t5, s0" -> ("add", ["t6", "t5", "s0"])
        """
        parts = [p for p in re.split(r',?\s+', instruction) if p]
        if not parts:
            return None, []
        return parts[0], parts[1:]

    def step(self):
        """
        Tek adım ilerlemek (bir komut yürütmek) için kullanılır.
        Komut kalmadıysa False döner.
        """
        if self.pc >= len(self.instructions):
            self.executed = True
            return False

        instruction = self.instructions[self.pc]
        try:
            self.execute_instruction(instruction)
        except Exception as e:
            print(f"Error executing instruction {instruction}: {e}")
            return False

        self.pc += 1
        return True

    def execute_instruction(self, instruction):
        opcode, args = self.parse_instruction(instruction)
        if not opcode:
            return  # Boş veya geçersiz satır

        # Yerel kısa fonksiyon (sık kullanım için)
        def R(reg_str):
            return self.parse_reg(reg_str)

        # R-Format Instructions
        if opcode == "add" and len(args) == 3:
            rd = R(args[0])
            rs = R(args[1])
            rt = R(args[2])
            self.registers[rd] = self.registers[rs] + self.registers[rt]

        elif opcode == "sub" and len(args) == 3:
            rd = R(args[0])
            rs = R(args[1])
            rt = R(args[2])
            self.registers[rd] = self.registers[rs] - self.registers[rt]

        elif opcode == "and" and len(args) == 3:
            rd = R(args[0])
            rs = R(args[1])
            rt = R(args[2])
            self.registers[rd] = self.registers[rs] & self.registers[rt]

        elif opcode == "or" and len(args) == 3:
            rd = R(args[0])
            rs = R(args[1])
            rt = R(args[2])
            self.registers[rd] = self.registers[rs] | self.registers[rt]

        elif opcode == "slt" and len(args) == 3:
            rd = R(args[0])
            rs = R(args[1])
            rt = R(args[2])
            self.registers[rd] = 1 if self.registers[rs] < self.registers[rt] else 0

        elif opcode == "sll" and len(args) == 3:
            rd = R(args[0])
            rt = R(args[1])
            shamt = int(args[2])
            self.registers[rd] = self.registers[rt] << shamt

        elif opcode == "srl" and len(args) == 3:
            rd = R(args[0])
            rt = R(args[1])
            shamt = int(args[2])
            self.registers[rd] = (self.registers[rt] >> shamt) & 0xFFFFFFFF

        # I-Format Instructions
        elif opcode == "addi" and len(args) == 3:
            rt = R(args[0])
            rs = R(args[1])
            imm = int(args[2])
            self.registers[rt] = self.registers[rs] + imm

        elif opcode == "lw" and len(args) == 2:
            rt = R(args[0])
            match = re.match(r'(-?\d+)\((\$?\w+)\)', args[1])
            if match:
                offset = int(match.group(1))
                rs = R(match.group(2))
                address = self.registers[rs] + offset
                self.registers[rt] = self.data_memory[address]
            else:
                raise ValueError(f"Invalid lw format: {instruction}")

        elif opcode == "sw" and len(args) == 2:
            rt = R(args[0])
            match = re.match(r'(-?\d+)\((\$?\w+)\)', args[1])
            if match:
                offset = int(match.group(1))
                rs = R(match.group(2))
                address = self.registers[rs] + offset
                self.data_memory[address] = self.registers[rt]
            else:
                raise ValueError(f"Invalid sw format: {instruction}")

        elif opcode == "beq" and len(args) == 3:
            rs = R(args[0])
            rt = R(args[1])
            label = args[2]
            if label in self.labels and self.registers[rs] == self.registers[rt]:
                self.pc = self.labels[label] - 1

        elif opcode == "bne" and len(args) == 3:
            rs = R(args[0])
            rt = R(args[1])
            label = args[2]
            if label in self.labels and self.registers[rs] != self.registers[rt]:
                self.pc = self.labels[label] - 1

        # J-Format Instructions
        elif opcode == "j" and len(args) == 1:
            label = args[0]
            if label in self.labels:
                self.pc = self.labels[label] - 1

        elif opcode == "jal" and len(args) == 1:
            label = args[0]
            if label in self.labels:
                self.registers[31] = self.pc + 1
                self.pc = self.labels[label] - 1

        elif opcode == "jr" and len(args) == 1:
            rs = R(args[0])
            self.pc = self.registers[rs] - 1

        else:
            raise ValueError(f"Unknown or malformed instruction: {instruction}")

    def reset(self):
        self.pc = 0
        self.registers = [0] * 32
        self.data_memory = [0] * 512
        self.instruction_memory = [None] * 512
        self.labels = {}
        self.instructions = []
        self.executed = False

    def convert_to_machine_code(self, instruction):
        """
        Basit bir şekilde assembly komutlarını 32-bit makine koduna çevirir.
        (Temel R, I, J formatlarını destekler)
        """
        opcode, args = self.parse_instruction(instruction)
        if not opcode:
            return "00000000000000000000000000000000"  # NOP

        # R, I, J formatlarının opcode'ları
        r_format = {
            "add": "000000", "sub": "000000", "and": "000000", 
            "or": "000000", "slt": "000000", "sll": "000000", 
            "srl": "000000"
        }

        i_format = {
            "addi": "001000", "lw": "100011", "sw": "101011", 
            "beq": "000100", "bne": "000101"
        }

        j_format = {
            "j": "000010", "jal": "000011"
        }

        # R-format function codları
        function_codes = {
            "add": "100000", "sub": "100010", "and": "100100", 
            "or": "100101", "slt": "101010", "sll": "000000", 
            "srl": "000010"
        }

        def to_5bit_binary(num):
            return format(num & 0x1F, '05b')

        def to_16bit_binary(num):
            return format(num & 0xFFFF, '016b')

        def to_26bit_binary(num):
            return format(num & 0x03FFFFFF, '026b')

        # Kısa fonksiyon
        def R(reg_str):
            return self.parse_reg(reg_str)

        try:
            if opcode in r_format:
                # R-format
                if opcode in ["add", "sub", "and", "or", "slt"]:
                    rd = R(args[0])
                    rs = R(args[1])
                    rt = R(args[2])
                    return (f"{r_format[opcode]}"
                            f"{to_5bit_binary(rs)}"
                            f"{to_5bit_binary(rt)}"
                            f"{to_5bit_binary(rd)}"
                            f"00000"
                            f"{function_codes[opcode]}")

                elif opcode in ["sll", "srl"]:
                    rd = R(args[0])
                    rt = R(args[1])
                    shamt = int(args[2])
                    return (f"{r_format[opcode]}00000"
                            f"{to_5bit_binary(rt)}"
                            f"{to_5bit_binary(rd)}"
                            f"{to_5bit_binary(shamt)}"
                            f"{function_codes[opcode]}")

            elif opcode in i_format:
                # I-format
                if opcode == "addi":
                    rt = R(args[0])
                    rs = R(args[1])
                    imm = int(args[2])
                    return (f"{i_format[opcode]}"
                            f"{to_5bit_binary(rs)}"
                            f"{to_5bit_binary(rt)}"
                            f"{to_16bit_binary(imm)}")

                elif opcode in ["lw", "sw"]:
                    rt = R(args[0])
                    match = re.match(r'(-?\d+)\((\$?\w+)\)', args[1])
                    if match:
                        offset = int(match.group(1))
                        rs = R(match.group(2))
                        return (f"{i_format[opcode]}"
                                f"{to_5bit_binary(rs)}"
                                f"{to_5bit_binary(rt)}"
                                f"{to_16bit_binary(offset)}")

                elif opcode in ["beq", "bne"]:
                    rs = R(args[0])
                    rt = R(args[1])
                    label = args[2]
                    label_address = self.labels.get(label, 0)
                    return (f"{i_format[opcode]}"
                            f"{to_5bit_binary(rs)}"
                            f"{to_5bit_binary(rt)}"
                            f"{to_16bit_binary(label_address)}")

            elif opcode in j_format:
                # J-format
                label = args[0]
                label_address = self.labels.get(label, 0)
                return f"{j_format[opcode]}{to_26bit_binary(label_address)}"

            # Eşleşme yoksa NOP
            return "00000000000000000000000000000000"

        except Exception:
            # Hata durumunda NOP
            return "00000000000000000000000000000000"


class MIPSSimulatorApp:
    def __init__(self, root):
        self.cpu = CPU()

        self.root = root
        self.root.title("MIPS Simulator")
        self.root.geometry("2200x1200")  # Pencere boyutu
        self.root.configure(bg="#2e2e2e")

        # Stil ayarları
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("TLabel", background="#2e2e2e", foreground="#ffffff", font=("Arial", 12, "bold"))
        style.configure("TButton", font=("Arial", 10, "bold"))
        style.configure("Header.TLabel", font=("Arial", 14, "bold"), foreground="#4caf50")

        # Buton stilleri
        style.configure("Run.TButton", background="#2196F3", foreground="#ffffff")
        style.map("Run.TButton", background=[('active', '#1976D2')])

        style.configure("Step.TButton", background="#4CAF50", foreground="#ffffff")
        style.map("Step.TButton", background=[('active', '#388E3C')])

        style.configure("Reset.TButton", background="#F44336", foreground="#ffffff")
        style.map("Reset.TButton", background=[('active', '#D32F2F')])

        main_frame = ttk.Frame(root, padding=10)
        main_frame.grid(row=0, column=0, sticky="nsew")

        # Grid konfigürasyonu
        root.grid_rowconfigure(0, weight=1)
        root.grid_columnconfigure(0, weight=1)

        main_frame.grid_rowconfigure(0, weight=1)
        main_frame.grid_rowconfigure(1, weight=1)
        main_frame.grid_rowconfigure(2, weight=1)
        main_frame.grid_rowconfigure(3, weight=0)
        main_frame.grid_columnconfigure(0, weight=1)

        # Satır 0: Assembly, Instruction Mem, Data Mem, Register File
        top_frame = ttk.Frame(main_frame)
        top_frame.grid(row=0, column=0, sticky="nsew")
        top_frame.grid_rowconfigure(0, weight=1)
        top_frame.grid_columnconfigure((0,1,2,3), weight=1, uniform="group1")

        # Assembly Code
        assembly_frame = ttk.Frame(top_frame, padding=5)
        assembly_frame.grid(row=0, column=0, sticky="nsew")
        assembly_frame.grid_rowconfigure(1, weight=1)
        assembly_frame.grid_columnconfigure(0, weight=1)

        ttk.Label(assembly_frame, text="Assembly Code", style="Header.TLabel").grid(row=0, column=0, sticky="w", pady=(0,5))
        self.assembly_text = ScrolledText(assembly_frame, font=("Courier", 10), bg="#1e1e1e", fg="#ffffff", insertbackground="#ffffff")
        self.assembly_text.grid(row=1, column=0, sticky="nsew")

        # Instruction Memory
        instruction_memory_frame = ttk.Frame(top_frame, padding=5)
        instruction_memory_frame.grid(row=0, column=1, sticky="nsew")
        instruction_memory_frame.grid_rowconfigure(1, weight=1)
        instruction_memory_frame.grid_columnconfigure(0, weight=1)

        ttk.Label(instruction_memory_frame, text="Instruction Memory", style="Header.TLabel").grid(row=0, column=0, sticky="w", pady=(0,5))
        self.instruction_memory_text = ScrolledText(instruction_memory_frame, font=("Courier", 10), bg="#1e1e1e", fg="#ffffff", state="disabled")
        self.instruction_memory_text.grid(row=1, column=0, sticky="nsew")

        # Data Memory
        data_memory_frame = ttk.Frame(top_frame, padding=5)
        data_memory_frame.grid(row=0, column=2, sticky="nsew")
        data_memory_frame.grid_rowconfigure(1, weight=1)
        data_memory_frame.grid_columnconfigure(0, weight=1)

        ttk.Label(data_memory_frame, text="Data Memory", style="Header.TLabel").grid(row=0, column=0, sticky="w", pady=(0,5))
        self.data_memory_text = ScrolledText(data_memory_frame, font=("Courier", 10), bg="#1e1e1e", fg="#ffffff", state="disabled")
        self.data_memory_text.grid(row=1, column=0, sticky="nsew")

        # Register File
        register_file_frame = ttk.Frame(top_frame, padding=5)
        register_file_frame.grid(row=0, column=3, sticky="nsew")
        register_file_frame.grid_rowconfigure(1, weight=1)
        register_file_frame.grid_columnconfigure(0, weight=1)

        ttk.Label(register_file_frame, text="Register File", style="Header.TLabel").grid(row=0, column=0, sticky="w", pady=(0,5))
        self.rf_text = ScrolledText(register_file_frame, font=("Courier", 10), bg="#1e1e1e", fg="#ffffff", state="disabled")
        self.rf_text.grid(row=1, column=0, sticky="nsew")

        # Satır 1: Machine Code
        machine_code_frame = ttk.Frame(main_frame, padding=5)
        machine_code_frame.grid(row=1, column=0, sticky="nsew")
        machine_code_frame.grid_rowconfigure(1, weight=1)
        machine_code_frame.grid_columnconfigure(0, weight=1)

        ttk.Label(machine_code_frame, text="Machine Code", style="Header.TLabel").grid(row=0, column=0, sticky="w", pady=(0,5))
        self.machine_code_text = ScrolledText(machine_code_frame, font=("Courier", 10), bg="#1e1e1e", fg="#ffffff", state="disabled")
        self.machine_code_text.grid(row=1, column=0, sticky="nsew")

        # Satır 2: Execution Trace
        trace_frame = ttk.Frame(main_frame, padding=5)
        trace_frame.grid(row=2, column=0, sticky="nsew")
        trace_frame.grid_rowconfigure(1, weight=1)
        trace_frame.grid_columnconfigure(0, weight=1)

        ttk.Label(trace_frame, text="Execution Trace", style="Header.TLabel").grid(row=0, column=0, sticky="w", pady=(0,5))
        self.trace_text = ScrolledText(trace_frame, font=("Courier", 10), bg="#1e1e1e", fg="#ffffff", state="disabled")
        self.trace_text.grid(row=1, column=0, sticky="nsew")

        # Satır 3: Butonlar
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=3, column=0, pady=10, sticky="ew")
        button_frame.grid_columnconfigure((0,1,2), weight=1)

        buttons = [
            ("Run Program", self.run_program, "Run.TButton"),
            ("Step", self.step_program, "Step.TButton"),
            ("Reset", self.reset_program, "Reset.TButton"),
        ]

        for i, (text, command, style_name) in enumerate(buttons):
            btn = ttk.Button(button_frame, text=text, command=command, style=style_name)
            btn.grid(row=0, column=i, padx=15, ipadx=10, ipady=5, sticky="ew")

    def load_program(self):
        program = self.assembly_text.get("1.0", tk.END).strip().split("\n")
        try:
            self.cpu.load_program(program)
            self.update_trace_display("Program loaded successfully.")
            self.update_instruction_memory_display()
            self.update_data_memory_display()
            self.update_rf_display()
            self.update_machine_code_display()
            return True
        except Exception as e:
            messagebox.showerror("Load Error", str(e))
            return False

    def step_program(self):
        try:
            if not self.cpu.instructions:
                if not self.load_program():
                    return

            if self.cpu.executed:
                messagebox.showinfo("Program finished", "Program has already finished.")
                return

            if self.step():
                self.update_instruction_memory_display()
                self.update_data_memory_display()
                self.update_rf_display()
                self.update_machine_code_display()

                if self.cpu.executed:
                    messagebox.showinfo("Program finished", "Program has completed execution.")

        except Exception as e:
            messagebox.showerror("Execution Error", str(e))

    def step(self):
        """
        Bir adım ilerleyerek komut yürütür.
        Komut kalmadıysa veya hata varsa False döndürür.
        """
        if self.cpu.pc >= len(self.cpu.instructions):
            self.cpu.executed = True
            return False

        current_instruction = self.cpu.instructions[self.cpu.pc]
        self.update_trace_display(f"Executing: {current_instruction}")

        try:
            self.cpu.execute_instruction(current_instruction)
            self.update_trace_display(f"PC: {self.cpu.pc}")
            # Değişen registerları trace'e basmak isterseniz buraya ekleyebilirsiniz
            # (Örnek olarak hepsini yazıyoruz)
            for i, reg in enumerate(self.cpu.registers):
                if reg != 0:
                    reg_name = f"R{i}"
                    self.update_trace_display(f"${self.cpu.register_names[i]} ({reg_name}): {reg}")

            self.cpu.pc += 1
            # Eğer son talimat da işlendiyse...
            if self.cpu.pc >= len(self.cpu.instructions):
                self.cpu.executed = True
            return True

        except Exception as e:
            messagebox.showerror("Error", f"Execution failed: {str(e)}")
            return False

    def run_program(self):
        if not self.cpu.instructions:
            if not self.load_program():
                return

        while not self.cpu.executed:
            if not self.step_program():
                break

    def reset_program(self):
        self.cpu.reset()
        self.update_trace_display("Program has been reset.")
        self.update_instruction_memory_display()
        self.update_data_memory_display()
        self.update_rf_display()
        self.update_machine_code_display()

    def update_instruction_memory_display(self):
        self.instruction_memory_text.config(state="normal")
        self.instruction_memory_text.delete("1.0", tk.END)
        for i, instruction in enumerate(self.cpu.instruction_memory):
            if instruction:
                address = i * 4  # her instruction 4 byte
                self.instruction_memory_text.insert(
                    tk.END, f"0x{address:03X}: {instruction}\n"
                )
        self.instruction_memory_text.config(state="disabled")

    def update_data_memory_display(self):
        self.data_memory_text.config(state="normal")
        self.data_memory_text.delete("1.0", tk.END)
        for i, val in enumerate(self.cpu.data_memory):
            # Basitçe tüm bellek adreslerini yazıyoruz (0x000 vs.)
            self.data_memory_text.insert(tk.END, f"0x{i:03X}: {val}\n")
        self.data_memory_text.config(state="disabled")

    def update_machine_code_display(self):
        self.machine_code_text.config(state="normal")
        self.machine_code_text.delete("1.0", tk.END)
        for i, instruction in enumerate(self.cpu.instructions):
            if instruction:
                machine_code = self.cpu.convert_to_machine_code(instruction)
                address = i * 4
                self.machine_code_text.insert(
                    tk.END, f"0x{address:03X}: {machine_code}  # {instruction}\n"
                )
        self.machine_code_text.config(state="disabled")

    def update_rf_display(self):
        self.rf_text.config(state="normal")
        self.rf_text.delete("1.0", tk.END)
        for i in range(32):
            reg_name = self.cpu.register_names[i]
            reg_value = self.cpu.registers[i]
            reg_num = f"R{i}"
            self.rf_text.insert(tk.END, f"${reg_name} ({reg_num}): {reg_value}\n")
        self.rf_text.config(state="disabled")

    def update_trace_display(self, message):
        self.trace_text.config(state="normal")
        self.trace_text.insert(tk.END, message + "\n")
        self.trace_text.see(tk.END)
        self.trace_text.config(state="disabled")


if __name__ == "__main__":
    root = tk.Tk()
    app = MIPSSimulatorApp(root)
    root.mainloop()
