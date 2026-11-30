# 🧱 Tetris

The falling-block puzzle for the Casio fx-CG100, played by the modern Tetris guideline rules (like play.tetris.com).

| | |
|---|---|
| **File** | [`tetris.py`](tetris.py) |
| **Type** | Game |
| **Runtime** | MicroPython 1.9.4 with `casioplot` |
| **Size** | 277 lines (the calculator limit is 300) |

## Controls

| Key | Action |
|---|---|
| ⬅️ / ➡️ | Move (hold to repeat) |
| ⬇️ | Soft drop (+1 point per row) |
| **EXE** | Hard drop (+2 points per row), start and play again |
| ⬆️ | Rotate right |
| **OK** | Rotate left |
| **DEL** | Hold (once per piece) |
| **0** | Pause: the screen goes blank white. Press **0** again to carry on |
| **AC** | Quit |

## Features

- Real-time timing: gravity, lock delay and key repeat are measured in milliseconds, so the speed doesn't change with how much is being drawn or whether you're moving
- Guideline fall speeds for levels 1–20 (1 second per row at level 1), soft drop 20× faster
- Lock delay of 0.5 s that resets when you move or rotate on the ground, up to 15 times per row
- SRS rotation both ways with the official wall kicks, including the I piece's own kick table
- Hold box, greyed out until the next piece locks
- 5-piece next queue, with the first piece shown larger
- 7-bag randomiser, ghost piece, and pieces that spawn in hidden rows above the board
- Guideline scoring × level: 100 / 300 / 500 / 800 for 1–4 lines, T-spins and mini T-spins (3-corner rule), back-to-back ×1.5, combos and all-clear bonuses
- Level up every 10 lines
- The last clear is named in the side panel (e.g. `T-SPIN DOUBLE`, `B2B COMBO 2`)

## Settings

```python
DAS=170;ARR=50;LD=500;LR=15;LC=150;GH=1;FT=30;CT=3
KCW=14;KCC=24;KHO=64;KPA=91
```

| Setting | What it does |
|---|---|
| `DAS` | Milliseconds a left/right key must be held before it repeats. |
| `ARR` | Milliseconds between repeats while held (`0` slides straight to the wall). |
| `LD` | Lock delay in milliseconds. |
| `LR` | How many moves or rotations can reset the lock delay on one row. |
| `LC` | How long full rows flash before they clear, in milliseconds. |
| `GH` | `1` shows the ghost piece, `0` hides it (slightly faster). |
| `FT`, `CT` | Only used without a clock, see below. |
| `KCW`, `KCC`, `KHO`, `KPA` | Key codes for rotate right, rotate left, hold and pause. |

## Timing and the clock

The game uses the calculator clock (`time.ticks_ms`) when there is one. If there isn't, it estimates time instead: each loop counts as `FT` ms and each cell drawn as `CT` ms. If pieces then fall too fast or too slow at level 1 (they should fall 1 row a second), adjust `FT` and `CT`.

## How to run

1. Copy `tetris.py` to the calculator.
2. Open it from the Python app.
3. Press **EXE** to start.
