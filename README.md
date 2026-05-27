# COMSOL Python Tools

Control COMSOL Multiphysics from Python (or AI coding assistants like Claude Code / Codex) via the [`mph`](https://pypi.org/project/mph/) library and COMSOL Server mode.

## How It Works

```
┌─────────────────┐     mph (Python)      ┌──────────────────┐
│  Claude Code /   │◄──────TCP 2036──────►│  COMSOL Server   │
│  Python Scripts  │                       │  (mphserver)     │
└─────────────────┘                        └──────┬───────────┘
                                                  │
                                           ┌──────▼───────────┐
                                           │  COMSOL GUI      │
                                           │  (same session)  │
                                           └──────────────────┘
```

Both Python and the COMSOL GUI connect to the **same** COMSOL Server instance, so changes made from Python are immediately visible in the GUI, and vice versa.

## Quick Start

### 1. Install Python dependency

```bash
pip install mph
```

### 2. Start COMSOL Server

```bat
tools\start_server.bat
```

This launches `comsolmphserver.exe -multi on -port 2036`. Keep the window open.

> Edit the `COMSOL_SERVER` path inside `start_server.bat` to match your installation.

### 3. Open model in COMSOL GUI

In COMSOL GUI, connect to the server:
- **Host:** `localhost`
- **Port:** `2036`

Then open your `.mph` model file.

### 4. Run Python tools

```bash
# List loaded models
python tools/list_server_models.py

# Connect and inspect active model
python tools/shared_session.py

# Deep inspect: parameters, geometry, mesh, physics, solver
python tools/inspect_model.py

# Clear all models from server memory
python tools/clear_server_models.py
```

## Tools

| Script | Description |
|--------|-------------|
| `start_server.bat` | Start COMSOL Server on port 2036 |
| `list_server_models.py` | List all models loaded on the server |
| `shared_session.py` | Connect to server and print active model info |
| `inspect_model.py` | Deep-dive: parameters, geometry, mesh, physics, studies, solver, problems |
| `clear_server_models.py` | Remove all models from server memory |

## Configuration

All scripts share the same connection settings at the top:

```python
PORT = 2036
VERSION = "6.3"   # Your COMSOL version
```

Adjust these to match your environment.

## Usage Rules

- **Don't save `.mph` from Python** unless explicitly needed. Prefer modifying the in-memory model and saving from COMSOL GUI.
- **Read back after changes:** Always re-check `model.problems()` and boundary selections after programmatic modifications.
- **Boundary ambiguity:** When boundary conditions are unclear, confirm domain/boundary IDs before changing them.

## Requirements

- COMSOL Multiphysics 5.6+ (tested with 6.3)
- Python 3.8+
- `mph` >= 1.2

## Extending

To programmatically modify and solve models:

```python
import mph

client = mph.Client(version="6.3", port=2036)
model = client.models()[0]

# Read parameters
print(model.parameters())

# Modify a parameter
model.parameter('length', '100[um]')

# Run a study
model.solve('std1')

# Evaluate results
max_disp = model.evaluate('max(comp1.u)')
print(f"Max displacement: {max_disp}")
```

See the [mph documentation](https://mph.readthedocs.io/) for the full API.

## License

MIT
