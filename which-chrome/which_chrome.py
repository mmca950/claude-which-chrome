#!/usr/bin/env python3
"""Map each Chrome browser connected to Claude (deviceId) to its profile and Google account.

Usage: python which_chrome.py [--json]
Read-only: changes nothing and sends nothing.
"""
import glob, json, os, re, sys

EXT = "fcoeoabgfenejglbffodgkkbkcdhcgfn"  # Claude in Chrome extension
UUID = rb'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}'


def user_data_dir():
    if sys.platform == "win32":
        return os.path.join(os.environ["LOCALAPPDATA"], "Google", "Chrome", "User Data")
    if sys.platform == "darwin":
        return os.path.expanduser("~/Library/Application Support/Google/Chrome")
    return os.path.expanduser("~/.config/google-chrome")


def device_id(profile_dir):
    """Latest bridgeDeviceId written by the extension in this profile (None if absent)."""
    d = os.path.join(profile_dir, "Local Extension Settings", EXT)
    files = [f for f in glob.glob(os.path.join(d, "*")) if f.endswith((".ldb", ".log"))]
    files.sort(key=lambda f: int(re.sub(r"\D", "", os.path.basename(f)) or 0))
    found = None
    for f in files:
        try:
            data = open(f, "rb").read()
        except OSError:
            continue
        # the key is "bridgeDeviceId" (sometimes cut down to "viceId" by LevelDB)
        for m in re.finditer(rb'viceId[^"]{0,16}"(' + UUID + rb')"', data):
            found = m.group(1).decode()
    return found


def main():
    root = user_data_dir()
    state = json.load(open(os.path.join(root, "Local State"), encoding="utf-8"))
    out = []
    for folder, info in state.get("profile", {}).get("info_cache", {}).items():
        out.append({
            "deviceId": device_id(os.path.join(root, folder)),
            "profile": info.get("name") or folder,
            "account": info.get("user_name") or "(no Google account)",
            "folder": folder,
        })
    if "--json" in sys.argv:
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        for r in out:
            print(f"{r['deviceId'] or '(Claude extension not connected)':38} | {r['profile']:15} | {r['account']}")


if __name__ == "__main__":
    main()
