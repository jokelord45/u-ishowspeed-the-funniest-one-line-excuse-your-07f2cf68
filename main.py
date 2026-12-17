"""The umbrella's resignation letter, condensed to a single line."""

import os

EXCUSE_PARTS = {
    "apology": "Sorry I vanished —",
    "offer": "the wind offered me a promotion to parachute,",
    "grudge": "and honestly, you've used me as a walking stick all summer.",
}


def umbrella_speaks() -> str:
    return " ".join(EXCUSE_PARTS.values())


if __name__ == "__main__":
    line = umbrella_speaks()
    assert 1 <= len(line) <= 200
    assert "\n" not in line and "parachute" in line and "walking stick" in line
    directory = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    filename = os.path.join(directory, "entry.txt")
    with open(filename, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(filename, 0o644)
    print(line, f"[{len(line)} chars]")
