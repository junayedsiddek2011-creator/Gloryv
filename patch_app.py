# -*- coding: utf-8 -*-
"""Applies the Gloryv app.py fixes. Idempotent. Keeps app.py.bak."""
import os
import shutil
import sys

APP = "app.py"

if not os.path.exists(APP):
    sys.exit("app.py not found — run this inside the repo root")

src = open(APP, encoding="utf-8").read()
orig = src
applied = []

# ── 1) load_accounts / save_accounts helpers ─────────────────────────────────
if "def load_accounts(" not in src:
    anchor = "def save_coupons(coupons: dict):"
    if anchor not in src:
        sys.exit("anchor save_coupons not found")
    helper = '''def load_accounts() -> list:
    """Generated accounts from accounts.json (used by restart / recover)."""
    if not os.path.exists(ACCOUNTS_FILE):
        return []
    try:
        with open(ACCOUNTS_FILE, "r", encoding="utf-8") as f:
            d = json.load(f)
            return d if isinstance(d, list) else []
    except Exception:
        return []


def save_accounts(accounts: list) -> None:
    try:
        tmp = ACCOUNTS_FILE + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(accounts, f, indent=2, ensure_ascii=False)
        os.replace(tmp, ACCOUNTS_FILE)
    except Exception:
        pass


'''
    src = src.replace(anchor, helper + anchor, 1)
    applied.append("load_accounts/save_accounts added")

# ── 2) release-version helper ───────────────────────────────────────────────
if "_current_release_version" not in src:
    anchor = "# ==================== CLAN / GUILD JOIN ===================="
    if anchor not in src:
        sys.exit("anchor CLAN/GUILD JOIN not found")
    helper = '''_REL_VER_FALLBACK = "OB55"
_rel_ver_memo = {"v": _REL_VER_FALLBACK, "ts": 0.0}


async def _current_release_version() -> str:
    """Live ReleaseVersion (OB bump safe, 30 min cache)."""
    now = time.time()
    if now - _rel_ver_memo["ts"] > 1800:
        try:
            rel, _cv, _su = await _get_version_config_cached()
            _rel_ver_memo["v"] = rel or _REL_VER_FALLBACK
        except Exception:
            pass
        _rel_ver_memo["ts"] = now
    return _rel_ver_memo["v"]


'''
    src = src.replace(anchor, helper + anchor, 1)
    applied.append("dynamic release version added")

# ── 3) hardcoded ReleaseVersion -> dynamic ─────────────────────────────────
if '"ReleaseVersion": "OB55",' in src:
    src = src.replace('"ReleaseVersion": "OB55",',
                      '"ReleaseVersion": await _current_release_version(),')
    applied.append("ReleaseVersion made dynamic")

# ── 4) MajorLogin must send X-GA-SV: 1 (first occurrence = gl_major_login) ──
old_gsv = '"X-GA-SV": str(int(time.time())),'
if old_gsv in src:
    src = src.replace(old_gsv, '"X-GA-SV": "1",', 1)
    applied.append("gl_major_login X-GA-SV -> 1")

# ── 5) junu prefix ─────────────────────────────────────────────────────────
if 'prefix="TOM_TxP_"' in src:
    src = src.replace('prefix="TOM_TxP_"', 'prefix="junu"')
    applied.append("generator prefix -> junu")
for old in ('create_four_accounts(region, clan_id, count, "TOM_")',
            'create_four_accounts(region, guild_id, count, "TOM_", owner_username=s["username"])'):
    if old in src:
        src = src.replace(old, old.replace('"TOM_"', '"junu"'))
        applied.append("create_four_accounts call -> junu")

# ── 6) persist generated accounts into accounts.json ───────────────────────
if "save_accounts(_acc_db)" not in src:
    anchor = "        # Save to team file\n"
    if anchor in src:
        block = ("        _acc_db = load_accounts()\n"
                 "        _acc_db.extend([dict(a) for a in accounts])\n"
                 "        save_accounts(_acc_db)\n\n")
        src = src.replace(anchor, block + anchor, 1)
        applied.append("accounts.json persistence added")

if src == orig:
    print("Nothing to patch — already applied.")
    sys.exit(0)

if not os.path.exists(APP + ".bak"):
    shutil.copy2(APP, APP + ".bak")

open(APP, "w", encoding="utf-8").write(src)
print("app.py patched:")
for a in applied:
    print("  +", a)
print("\nBackup: app.py.bak")
print("Now: python -c \"import app\"  then  python app.py")
