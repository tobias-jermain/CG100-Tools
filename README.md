<div align="center">

# 🧮 CG100 Tools

### Games and tools for the **Casio fx-CG100**

![Platform](https://img.shields.io/badge/platform-Casio%20fx--CG100-blue?style=for-the-badge)
![Language](https://img.shields.io/badge/MicroPython-1.9.4-yellow?style=for-the-badge&logo=python&logoColor=white)
![Library](https://img.shields.io/badge/library-casioplot-green?style=for-the-badge)

<img src="image.jpg" alt="tobias-jermain / CG100-Tools" width="640">

*Small programs, written to fit and run on the fx-CG100 without modifying the binaries/OS..*

</div>

---

## 📦 Programs

| Program | Type | Description |
|---|---|---|
| [🟡 **PAC-MAN**](pacman/description.md) | 🎮 Game | Pac-Man style arcade game with four ghosts, power pellets, fruit and endless levels |
| [🐤 **Flappy Bird**](flappybird/description.md) | 🎮 Game | Flappy Bird clone with animated bird, scrolling scenery, medals and rising difficulty |
| [🌾 **Golden Realm**](goldenrealm/description.md) | 🎮 Game | Cozy farming speedrun through golden fields and green valleys, with wind, smoke and butterflies |
| [🧱 **Tetris**](tetris/description.md) | 🎮 Game | Guideline Tetris with real-time timing, SRS rotation, hold, a 5-piece queue, T-spins and a pause screen |
| [🟥 **Rubix**](rubix/description.md) | 🛠️ Tool | 3D Rubik's cube solver for 2×2 and 3×3 with animated turns, plus a speedcubing timer with averages |
| [⚡ **Circuit Solver**](circuitsolver/description.md) | 🛠️ Tool | Build DC circuits and get every current, voltage and power as exact fractions, with animated current flow |
| [🎬 **Video Player**](video/description.md) | 🛠️ Tool | Plays short, blocky colour clips made from a GIF with the included PC converter |
| [🧩 **Template**](template/description.md) | 🛠️ Starter | Blank starting point for a new program: copy it and rename |

Each program has its own folder containing the code and a `description.md` that explains what it does and how to use it.

## 🚀 Getting started

1. **Download** the `.py` file from the program's folder.
2. **Copy** it to your calculator.
3. **Open** it in the Python app and run it.

## 🗂️ Repository layout

```text
CG100-Tools/
├── README.md
├── CONTRIBUTING.md
├── template/
│   ├── template.py
│   └── description.md
├── pacman/
│   ├── pacman.py
│   └── description.md
├── flappybird/
│   ├── flappybird.py
│   └── description.md
├── goldenrealm/
│   ├── goldenrealm.py
│   └── description.md
├── tetris/
│   ├── tetris.py
│   └── description.md
└── rubix/
    ├── rubix.py
    ├── rubixtimer.py
└── circuitsolver/
    ├── circuitsolver.py
└── video/
    ├── video.py
    ├── mkvideo.py
    └── description.md
```

New programs follow the same pattern: one folder per program, with the code and a `description.md`. Start by copying the [`template/`](template/description.md) folder.

## ⚙️ Requirements

- Casio **fx-CG100**
- MicroPython **1.9.4** with the `casioplot` module
- Programs of at most **300 lines** (the calculator's limit)

## 📝 Notes

- Programs are written compactly, with short names and little whitespace, to keep memory use low.
- Games often have a speed setting near the top of the file, such as `SPD` in PAC-MAN. Change it if a game runs too fast or too slow.

## 🤝 Contributing

Want to add a game or tool? Read [CONTRIBUTING.md](CONTRIBUTING.md) for branch naming, commit style and how to structure a program.
