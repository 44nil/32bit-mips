# Makefile for MIPS Simulator

# Variables
PYTHON = python
SCRIPT = simulator.py

# Default target
all: run

# Run the simulator
run:
	$(PYTHON) $(SCRIPT)

# Clean temporary files
clean:
	rm -f *.pyc *.pyo __pycache__/*

# Create standalone executable using pyinstaller
build:
	pyinstaller --onefile $(SCRIPT)

# Help
help:
	@echo "Makefile targets:"
	@echo "  run      - Run the MIPS simulator"
	@echo "  clean    - Remove temporary files"
	@echo "  build    - Create standalone executable using PyInstaller"
	@echo "  help     - Show this help message"
