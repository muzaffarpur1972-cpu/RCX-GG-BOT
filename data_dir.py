"""Persistent state directory (mount a Railway Volume here)."""
import os
import shutil

_CODE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.environ.get("DATA_DIR", "/data")
os.makedirs(DATA_DIR, exist_ok=True)

# One-time seed: copy bundled state files into an empty data dir.
for _name in ("accounts.json", "token_cache.json", "devices.json",
              "clan_state.json", "glory.json", "clan_history.json"):
    _src = os.path.join(_CODE_DIR, _name)
    _dst = os.path.join(DATA_DIR, _name)
    if os.path.exists(_src) and not os.path.exists(_dst):
        shutil.copy2(_src, _dst)
