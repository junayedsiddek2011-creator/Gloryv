# preflight.py — build-time self check
import importlib
import sys

FAIL = []

for m in ("aiohttp", "httpx", "requests", "urllib3", "colorama",
          "Crypto.Cipher.AES", "Crypto.Util.Padding",
          "protobuf_decoder.protobuf_decoder", "google.protobuf"):
    try:
        importlib.import_module(m)
    except Exception as e:
        FAIL.append(f"import {m}: {e}")

for m in ("REIFF_pb2", "REITeam_pb2", "thunderFF_pb2", "StartMatch_pb2",
          "reqClan_pb2", "infoClan_pb2", "message_ids"):
    try:
        importlib.import_module(m)
    except Exception as e:
        FAIL.append(f"import {m}: {e}")

try:
    from guest_generator import AccountGenerator, build_login_and_data_payloads
    major, login = build_login_and_data_payloads("tok", "openid", 4, "1.132.21")
    if not (isinstance(major, bytes) and isinstance(login, bytes) and major != login):
        FAIL.append("build_login_and_data_payloads returned bad payloads")
except Exception as e:
    FAIL.append(f"guest_generator: {e}")

try:
    import br_engine
    need = ("set_bot_state", "account_loop_guest", "cache_get", "cache_set",
            "cache_invalidate", "cancel_matches_for_uid",
            "refresh_account_profile", "MAX_CONCURRENT_MATCHES",
            "MATCH_IDLE_TIMEOUT", "MATCH_SEARCH_TIMEOUT", "TOKEN_CACHE_TTL")
    missing = [n for n in need if not hasattr(br_engine, n)]
    if missing:
        FAIL.append(f"br_engine missing symbols (obfuscation/integrity failed): {missing}")
except Exception as e:
    FAIL.append(f"br_engine: {e}")

print("python:", sys.version.split()[0])
if FAIL:
    print("\n".join("  ✗ " + f for f in FAIL))
    sys.exit(1)
print("  ✓ preflight OK")
