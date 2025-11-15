"""Load secrets from a repository-level `secrets.json` file with an environment
variable fallback.

Place `secrets.json` in the project root (same level as `main.py`) with keys like:
{
  "GOOGLE_API_KEY": "...",
  "PEXELS_API_KEY": "..."
}

This module exposes `get_secret(name, default=None)` which prefers values from
the file and falls back to environment variables for compatibility.
"""
from pathlib import Path
import json
import os

ROOT = Path(__file__).resolve().parents[1]
SECRETS_PATH = ROOT / "secrets.json"


def _load_secrets():
    if SECRETS_PATH.exists():
        try:
            text = SECRETS_PATH.read_text(encoding="utf-8")
            return json.loads(text)
        except Exception as e:
            print(f"⚠️ Failed to read/parse {SECRETS_PATH}: {e}")
    return {}


_SECRETS = _load_secrets()


def get_secret(name, default=None):
    """Return secret value by name from secrets.json, falling back to environment variable."""
    val = _SECRETS.get(name)
    if val is not None:
        return val
    return os.environ.get(name, default)
