# Graph Theory Project — Package Delivery Routing System

This repository contains a small GUI application `package.py` that demonstrates graph algorithms for a package-delivery routing system. The app uses a sample road network (cities and weighted routes) and provides:

- Add / remove cities and routes
- Compute shortest paths (weight = distance)
- Compute Minimum Spanning Tree (MST)
- Show connected components and suggest delivery center candidates (closeness centrality)
- Visualize the graph and MST using Matplotlib

## Files added
- `package.py` — the GUI application (main entry)
- `requirements.txt` — runtime dependencies
- `pyproject.toml` — minimal packaging metadata
- `LICENSE` — MIT license
- `.gitignore` — recommended ignores for Python projects

## Prerequisites
- Python 3.8 or newer
- On Windows, the default Python installer typically includes `tkinter` (required for the GUI). If you don't have `tkinter`, install the matching Tcl/Tk package or use the official Windows installer.
- `pip` for installing dependencies

## Install (Windows PowerShell)
1. Create and activate a virtual environment (recommended):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Run the GUI:

```powershell
python package.py
```

When the app opens, use the left panel to add/remove cities and routes, compute shortest paths, or run network analyses. The right panel displays output and has a button to visualize the graph.

## Dependencies
This project uses:

- `networkx` — graph algorithms and structures
- `matplotlib` — plotting and visualization

See `requirements.txt` for pinned dependency lines.

## Troubleshooting
- If the GUI does not start, ensure `tkinter` is available for your Python build. On some distributions you may need to install additional OS packages.
- If `matplotlib` shows backend errors, try installing a GUI backend (default backends usually work on Windows).

## License
This project is licensed under the MIT License — see the `LICENSE` file.

## Author
Muhammad Ahmed 
