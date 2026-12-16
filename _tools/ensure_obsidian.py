#!/usr/bin/env python3
"""Make sure Obsidian serves the obsidian-syv MCP before an agent session starts.

Used as a Claude Code SessionStart hook in this repo. If nothing listens on
127.0.0.1:27200 (the MCP Connector plugin), it launches Obsidian on this vault
through Hyprland (workspace 9, silent) and waits until the port answers.
Always exits 0: a missing Obsidian must never block a session.
"""
import os
import shutil
import socket
import subprocess
import sys
import time
from pathlib import Path

PORT = 27200
VAULT = Path(__file__).resolve().parent.parent
OBSIDIAN = "/opt/Obsidian/obsidian"
WAIT_S = 25


def listening() -> bool:
    try:
        with socket.create_connection(("127.0.0.1", PORT), timeout=0.5):
            return True
    except OSError:
        return False


def main() -> int:
    if listening():
        return 0
    if not (os.path.exists(OBSIDIAN) and shutil.which("hyprctl")
            and os.environ.get("HYPRLAND_INSTANCE_SIGNATURE")):
        print("obsidian-syv: Obsidian no está abierto y no hay Hyprland para lanzarlo.")
        return 0
    uri = f"obsidian://open?path={VAULT}"
    cmd = f'hl.dsp.exec_cmd("{OBSIDIAN} \\"{uri}\\"", {{ workspace = "9 silent" }})'
    out = subprocess.run(["hyprctl", "dispatch", cmd], capture_output=True, text=True)
    if out.stdout.strip() != "ok":
        print(f"obsidian-syv: hyprctl respondió {out.stdout.strip() or out.stderr.strip()}")
        return 0
    deadline = time.monotonic() + WAIT_S
    while time.monotonic() < deadline:
        if listening():
            print("obsidian-syv: Obsidian lanzado, MCP listo en 127.0.0.1:27200.")
            return 0
        time.sleep(1)
    print("obsidian-syv: Obsidian lanzado, pero el MCP no respondió a tiempo.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
