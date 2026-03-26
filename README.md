# KuberSim

Interactive Kubernetes learning simulator with a full-screen terminal UI.

The app uses `textual`, which takes over the current terminal screen in an alternate buffer,
redraws in place, handles keyboard input in a loop, and restores the cursor when you quit.

## Install

For a one-time local developer install that gives you the `kubersim` command:

```bash
pip install -e .
```

If you prefer, you can still install dependencies directly:

```bash
pip install -r requirements.txt
```

## Run

After `pip install -e .`, run:

```bash
kubersim
```

You can also still run:

```bash
python -m kubersim
python main.py
```

## Controls

- `1`: Architecture placeholder
- `2`: Scheduling placeholder
- `q`: Quit
