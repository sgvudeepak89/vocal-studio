#!/usr/bin/env python3
"""
On first run it creates a private virtual environment in ./.venv
and installs requirements.txt into it. later run starts immediately,
if requirements.txt is changed, it will be reinstalled.

python run.py
"""

from __future__ import annotations

import hashlib
import os
import subprocess
import sys
import venv
from pathlib import Path

ROOT= Path(__file__).resolve().parent
VENV = ROOT / ".venv"
REQUIREMENTS = ROOT / "requirements.txt"
STAMP = VENV / "stamp"

def venv_python() -> Path:
  return VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")

