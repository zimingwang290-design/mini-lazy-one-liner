"""This program writes one lazy one-liner to entry.txt for a make.fun contest entry."""

import os
import pathlib

MAX_CHARS = 200
ENTRY_TEXT = "I set a timer to motivate myself, but now I'm rooting for the timer to run out so I can rest."

def main():
    assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS
    assert ENTRY_TEXT.strip() != ""
    assert "\n" not in ENTRY_TEXT

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = pathlib.Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    file_path = out_path / "entry.txt"
    file_path.write_bytes(ENTRY_TEXT.encode("utf-8"))
    file_path.chmod(0o644)
    print(len(ENTRY_TEXT))

if __name__ == "__main__":
    main()

# Entry note: the narrator set a Pomodoro timer in good faith,
# then quietly defected - cheering for the countdown instead of
# working against it. The loyalty switch is the whole joke.
