"""Root entry point for the Vice City browser engine on Wasmer.

The original engine is kept in game-engine/. Running it through this file
keeps the Anybuild project at the repository root, so its Wasmer artifact
and deployment manifest use the same .anybuild directory.
"""

from pathlib import Path
import os
import runpy
import sys

ROOT = Path(__file__).resolve().parent
ENGINE_DIR = ROOT / "game-engine"
ENGINE_SERVER = ENGINE_DIR / "server.py"

if not ENGINE_SERVER.is_file():
    raise FileNotFoundError(f"Game engine server is missing: {ENGINE_SERVER}")

# The engine uses relative paths for dist/, saves/, caches, and archives.
os.chdir(ENGINE_DIR)
sys.path.insert(0, str(ENGINE_DIR))

# Preserve CLI arguments such as --port supplied by Anybuild.
runpy.run_path(str(ENGINE_SERVER), run_name="__main__")
