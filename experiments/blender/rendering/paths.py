"""Resolve media independently of the working directory and source meal files."""

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(os.environ.get('OBIAD_BLENDER_OUT', ROOT / 'out')).resolve()
