# Tic Tac Toe Ultimate

A responsive, self-contained interactive Tic-Tac-Toe game embedded in Streamlit.

## Included
- Neon arcade-style responsive UI
- Classic 3x3, Infinity 4x4, 5x5, 6x6, 7x7 and 8x8 boards
- 2-player or vs Bot modes
- Easy, Medium and Hard bot levels
- Horizontal, vertical and diagonal winning-line SVG animation
- Scoreboard and statistics popup
- Hint and Undo
- Sound toggle
- Four color themes
- Restart and Play Again

Note: Bot difficulty is a lightweight heuristic (hard mode uses classic 3x3 priorities, not a full search for larger boards). The language toggle is a visual selector; full Urdu translation is not included yet.

## Windows PowerShell setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

If PowerShell blocks activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```
