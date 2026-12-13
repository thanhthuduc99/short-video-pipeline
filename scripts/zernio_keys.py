"""Manage several Zernio API keys (one per brand or workspace). Keys never appear in the output.

usage:
  python zernio_keys.py add <name>      prompt for a key (hidden input) and save it as ZERNIO_API_KEY__<NAME>
  python zernio_keys.py list            key names found, where each comes from, and a check against the API
  python zernio_keys.py remove <name>   delete a saved key

Saved keys live in ~/.zernio/.env. The loader also reads (first match wins):
  1. environment variables  ZERNIO_API_KEY (name "default") and ZERNIO_API_KEY__<NAME>
  2. a .env file in the current folder or its parents
  3. ~/.zernio/.env
"""
import getpass, os, re, sys
from pathlib import Path

import requests

API = "https://api.zernio.com/v2"
STORE = Path.home() / ".zernio" / ".env"
PAT = re.compile(r"^ZERNIO_API_KEY(?:__([A-Z0-9_]+))?\s*=\s*(.*)$")


def _name(var_suffix):
    return (var_suffix or "default").lower()


def _var(name):
    return "ZERNIO_API_KEY" if name.lower() == "default" else "ZERNIO_API_KEY__" + re.sub(r"[^A-Z0-9_]", "_", name.upper())


def _parse(path):
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = PAT.match(line.strip())
        if m and m.group(2).strip().strip('"').strip("'"):
            out[_name(m.group(1))] = m.group(2).strip().strip('"').strip("'")
    return out


def load_keys():
    """{name: (key, source)} from env vars, .env files in cwd parents, then ~/.zernio/.env."""
    keys = {}
    for var, val in os.environ.items():
        m = PAT.match(f"{var}={val}")
        if m and val.strip():
            keys.setdefault(_name(m.group(1)), (val.strip(), "env var"))
    for d in [Path.cwd(), *Path.cwd().parents]:
        if (d / ".env").is_file():
            for n, k in _parse(d / ".env").items():
                keys.setdefault(n, (k, str(d / ".env")))
    if STORE.is_file():
        for n, k in _parse(STORE).items():
            keys.setdefault(n, (k, str(STORE)))
    return keys


def get_key(name):
    keys = load_keys()
    if name.lower() not in keys:
        sys.exit(f"no Zernio key named '{name}'. Known: {', '.join(sorted(keys)) or 'none'}. Add one: python zernio_keys.py add {name}")
    return keys[name.lower()][0]


def _write_store(lines):
    STORE.parent.mkdir(parents=True, exist_ok=True)
    STORE.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")
    try:
        os.chmod(STORE, 0o600)
    except OSError:
        pass


def add(name):
    key = getpass.getpass(f"Zernio API key for '{name}' (input hidden): ").strip()
    if not key.startswith("sk_"):
        sys.exit("that does not look like a Zernio key (sk_...); nothing saved")
    r = requests.get(f"{API}/accounts", headers={"Authorization": f"Bearer {key}"}, params={"limit": 100}, timeout=30)
    if r.status_code == 401:
        sys.exit("Zernio rejected the key (401); nothing saved")
    var = _var(name)
    lines = [l for l in (STORE.read_text(encoding="utf-8").splitlines() if STORE.is_file() else []) if not l.startswith(var + "=")]
    _write_store(lines + [f"{var}={key}"])
    n = len(r.json().get("data", [])) if r.ok else "?"
    print(f"saved '{name.lower()}' in {STORE} ({n} connected accounts)")


def remove(name):
    var = _var(name)
    lines = STORE.read_text(encoding="utf-8").splitlines() if STORE.is_file() else []
    keep = [l for l in lines if not l.startswith(var + "=")]
    if len(keep) == len(lines):
        sys.exit(f"'{name}' is not in {STORE} (keys from env vars or project .env files must be removed there)")
    _write_store(keep)
    print(f"removed '{name.lower()}'")


def list_keys():
    keys = load_keys()
    if not keys:
        print("no Zernio keys. Add one: python zernio_keys.py add <name>")
    for n, (k, src) in sorted(keys.items()):
        r = requests.get(f"{API}/accounts", headers={"Authorization": f"Bearer {k}"}, params={"limit": 100}, timeout=30)
        state = f"{len(r.json().get('data', []))} accounts" if r.ok else f"HTTP {r.status_code}"
        print(f"{n:<24} {state:<14} {src}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    a = sys.argv[1:]
    if a[:1] == ["add"] and len(a) == 2:
        add(a[1])
    elif a[:1] == ["remove"] and len(a) == 2:
        remove(a[1])
    elif a[:1] == ["list"]:
        list_keys()
    else:
        sys.exit(__doc__)
