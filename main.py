#!/usr/bin/env python3

from kubersim.engine.simulator import Simulator


def main() -> None:
    try:
        simulator = Simulator()
        simulator.run()
    except ModuleNotFoundError as error:
        missing_module = error.name or "textual"
        raise SystemExit(
            f"Missing dependency: {missing_module}. Install it with: pip install textual"
        ) from error


if __name__ == "__main__":
    main()
