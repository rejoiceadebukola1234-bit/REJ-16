REJ-16/
│
├── README.md
├── LICENSE
├── .gitignore
│
├── docs/
│   ├── architecture/
│   ├── instruction-set/
│   ├── memory/
│   └── specifications/
│
├── cpu/
│   ├── registers/
│   ├── alu/
│   ├── control_unit/
│   ├── decoder/
│   ├── execution/
│   ├── interrupts/
│   └── processor.py
│
├── memory/
│   ├── ram.py
│   ├── rom.py
│   ├── stack.py
│   └── memory_map.py
│
├── assembler/
│   ├── lexer.py
│   ├── parser.py
│   ├── encoder.py
│   └── assembler.py
│
├── simulator/
│   ├── engine.py
│   ├── debugger.py
│   ├── monitor.py
│   └── visualizer.py
│
├── peripherals/
│   ├── timer.py
│   ├── keyboard.py
│   ├── display.py
│   └── gpio.py
│
├── compiler/
│
├── programs/
│   ├── hello_world.asm
│   ├── calculator.asm
│   └── fibonacci.asm
│
├── tests/
│
└── examples/
