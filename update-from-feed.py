#!/usr/bin/env python3
"""Update this PKGBUILD to a Strata release, from the release's signed update feed.

    ./update-from-feed.py                 the latest release
    ./update-from-feed.py --tag v0.2.28   a given release
    ./update-from-feed.py --dry-run       show the changes, write nothing

What it does:
  1. downloads strata-feed.json, strata-feed.json.sig and install-manifest.txt of the release;
  2. checks the feed's Ed25519 signature with the keys of the installed Terminal (/usr/lib/strata-bin/terminal, the
     same check `strata update` makes; --no-verify skips it, --terminal DIR names another Terminal);
  3. takes the Terminal (strata-control) for linux-x86_64 from install-manifest.txt, and the newest linux-x86_64 CUDA
     package of the chosen variant (default cuda13) of the main engine and of every model-shape engine from the feed.
     The feed often points at engines of earlier releases: the release tag is read from each package's URL;
  4. hashes the release's LICENSE;
  5. rewrites pkgver, pkgrel, _control, _engines, sha256sums and the nvidia-utils minimum in the PKGBUILD, and
     regenerates .SRCINFO (makepkg --printsrcinfo).

pkgrel goes back to 1 with a new pkgver, and goes up by one when only the engines changed. Nothing else in the PKGBUILD is
touched. Only the Python standard library is used; the signature check runs in the Terminal's own Python.
"""
from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

REPO = "Niko1221/Strata"
DL = f"https://github.com/{REPO}/releases/download"
PLATFORM = "linux-x86_64"
HERE = Path(__file__).resolve().parent
PKGBUILD = HERE / "PKGBUILD"
UA = {"User-Agent": "strata-engine-bin-updater"}

VERIFY = r"""
import sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
from strata_control import feed, signing
payload, sig = Path(sys.argv[2]).read_bytes(), Path(sys.argv[3]).read_bytes()
f = feed.verify_and_parse(payload, sig, source=sys.argv[2], trusted=signing.load_trusted_keys())
print(f"signed by {f.key_id}, sequence {f.sequence}, channel {f.channel}")
"""


def die(msg: str) -> None:
    sys.exit(f"update-from-feed: {msg}")


def get(url: str) -> bytes:
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
            return r.read()
    except OSError as e:
        die(f"{url}: {e}")


def version_key(v: str) -> tuple[int, ...]:
    return tuple(int(x) for x in re.findall(r"\d+", v))


def latest_tag() -> str:
    return json.loads(get(f"https://api.github.com/repos/{REPO}/releases/latest"))["tag_name"]


def tag_and_file(url: str, release_tag: str) -> tuple[str, str]:
    """A feed URL is either absolute (another release's asset) or a bare file name (an asset of this release)."""
    if "/" not in url:
        return release_tag, url
    m = re.fullmatch(rf"https://github\.com/{re.escape(REPO)}/releases/(?:download/([^/]+)|latest/download)/([^/]+)", url)
    if not m:
        die(f"unexpected package URL in the feed: {url}")
    return (m.group(1) or release_tag), m.group(2)


def newest(packages: list[dict], variant: str) -> dict | None:
    fit = [p for p in packages if p.get("platform") == PLATFORM and p.get("backend") == "cuda" and p.get("variant") == variant]
    return max(fit, key=lambda p: version_key(p["version"]), default=None)


def current_engine_order(text: str) -> list[str]:
    block = re.search(r"^_engines=\((.*?)^\)", text, re.S | re.M)
    return re.findall(r'^\s*"([^:"]+):', block.group(1), re.M) if block else []


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tag", help="release tag, e.g. v0.2.28 (default: the latest release)")
    ap.add_argument("--variant", default="cuda13", help="CUDA package variant (default cuda13)")
    ap.add_argument("--terminal", default="/usr/lib/strata-bin/terminal", help="the Terminal whose keys check the feed")
    ap.add_argument("--no-verify", action="store_true", help="do not check the feed's signature")
    ap.add_argument("--dry-run", action="store_true", help="print the changes, write nothing")
    a = ap.parse_args()

    tag = a.tag or latest_tag()
    pkgver = tag.lstrip("v")
    print(f"release {tag}")

    with tempfile.TemporaryDirectory(prefix="strata-feed-") as tmp:
        feed_path, sig_path = Path(tmp, "strata-feed.json"), Path(tmp, "strata-feed.json.sig")
        feed_path.write_bytes(get(f"{DL}/{tag}/strata-feed.json"))
        sig_path.write_bytes(get(f"{DL}/{tag}/strata-feed.json.sig"))
        manifest = get(f"{DL}/{tag}/install-manifest.txt").decode()
        if a.no_verify:
            print("feed signature: NOT checked (--no-verify)")
        else:
            py = Path(a.terminal, "python/bin/python3")
            if not py.is_file():
                die(f"no Terminal at {a.terminal} to check the feed's signature (install strata-engine-bin, use --terminal DIR or --no-verify)")
            r = subprocess.run([str(py), "-I", "-c", VERIFY, a.terminal, str(feed_path), str(sig_path)], capture_output=True, text=True)
            if r.returncode != 0:
                die("the feed's signature does not check out:\n" + (r.stderr.strip().splitlines() or ["?"])[-1])
            print("feed signature: " + r.stdout.strip())
        feed = json.loads(feed_path.read_bytes())

    app = (feed.get("app") or {}).get("version")
    if app and app != pkgver:
        die(f"the feed of {tag} is for app version {app}, not {pkgver}")

    # the Terminal: install-manifest.txt is what install.sh reads ("<platform> <version> <file> <sha256> <bytes>")
    rows = [line.split() for line in manifest.splitlines() if line.startswith(PLATFORM + " ")]
    if len(rows) != 1 or len(rows[0]) < 4:
        die(f"install-manifest.txt has no single {PLATFORM} line")
    _, control, control_file, control_sha = rows[0][:4]
    if control_file != f"strata-control-{control}-{PLATFORM}.tar.gz":
        die(f"unexpected Terminal file name {control_file}")
    for p in (feed.get("control") or {}).get("packages", []):
        if p.get("platform") == PLATFORM and p.get("sha256") != control_sha:
            die(f"the feed and install-manifest.txt disagree on the Terminal's sha256 ({p.get('sha256')} vs {control_sha})")

    # the engines: main engine first, then the shapes in the PKGBUILD's order, then any new shape
    picked: list[tuple[str, dict]] = []
    main_pkg = newest((feed.get("engine") or {}).get("packages", []), a.variant)
    if not main_pkg:
        die(f"the feed has no {PLATFORM} cuda {a.variant} engine")
    picked.append(("engine", main_pkg))
    shapes: dict[str, list[dict]] = {}
    for p in (feed.get("shape_engines") or {}).get("packages", []):
        shapes.setdefault(p.get("shape"), []).append(p)
    text = PKGBUILD.read_text()
    order = [s for s in current_engine_order(text) if s != "engine"]
    for s in order + sorted(set(shapes) - set(order)):
        pkg = newest(shapes.get(s, []), a.variant)
        if pkg is None:
            print(f"WARNING: no {PLATFORM} cuda {a.variant} package for shape {s} in the feed: dropped")
            continue
        if s not in order:
            print(f"NOTE: new model shape in the feed: {s}")
        picked.append((s, pkg))

    engines, sums = [], [control_sha]
    for s, p in picked:
        etag, efile = tag_and_file(p["url"], tag)
        if not re.fullmatch(r"[0-9a-f]{64}", p.get("sha256", "")):
            die(f"{efile}: no sha256 in the feed")
        engines.append(f'  "{s}:{p["version"]}:{etag}:{efile}"')
        sums.append(p["sha256"])
        print(f"  {s:9} {p['version']:9} {etag:8} {efile}")
    sums.append(hashlib.sha256(get(f"https://raw.githubusercontent.com/{REPO}/{tag}/LICENSE")).hexdigest())
    drivers = [p.get("min_driver", {}).get("nvidia") for _, p in picked if p.get("min_driver", {}).get("nvidia")]
    driver = max(drivers, key=version_key) if drivers else None
    print(f"  terminal  {control}  {control_file}" + (f"\n  driver    nvidia-utils>={driver}" if driver else ""))

    # rewrite
    new = text
    old_ver = re.search(r"^pkgver=(\S+)", text, re.M).group(1)
    old_rel = int(re.search(r"^pkgrel=(\d+)", text, re.M).group(1))
    new = re.sub(r"^_control=\S+(\s+#.*)?$", f"_control={control}     # the Terminal (strata-control) of release {pkgver}, from install-manifest.txt", new, flags=re.M)
    new = re.sub(r"^_engines=\(.*?^\)", "_engines=(\n" + "\n".join(engines) + "\n)", new, flags=re.S | re.M)
    new = re.sub(r"^sha256sums=\(.*?\)", "sha256sums=(" + "\n            ".join(f"'{h}'" for h in sums) + ")", new, flags=re.S | re.M)
    new = re.sub(r"(# Release assets\. The update feed of )\S+( \(strata-feed\.json\))", rf"\g<1>{pkgver}\g<2>", new)
    if driver:
        new = re.sub(r"'nvidia-utils>=[0-9.]+'", f"'nvidia-utils>={driver}'", new)
    new = re.sub(r"^pkgver=\S+", f"pkgver={pkgver}", new, flags=re.M)
    if pkgver != old_ver:
        rel = 1
    else:
        rel = old_rel + 1 if new != text else old_rel
    new = re.sub(r"^pkgrel=\d+", f"pkgrel={rel}", new, flags=re.M)

    if new == text:
        print(f"PKGBUILD is already at {pkgver}-{old_rel}: nothing to do")
        return
    sys.stdout.writelines(difflib.unified_diff(text.splitlines(True), new.splitlines(True), "PKGBUILD", "PKGBUILD (new)"))
    if a.dry_run:
        print("dry run: nothing written")
        return
    PKGBUILD.write_text(new)
    srcinfo = subprocess.run(["makepkg", "--printsrcinfo"], cwd=HERE, capture_output=True, text=True)
    if srcinfo.returncode != 0:
        die("makepkg --printsrcinfo failed:\n" + srcinfo.stderr)
    (HERE / ".SRCINFO").write_text(srcinfo.stdout)
    print(f"wrote PKGBUILD and .SRCINFO for {pkgver}-{rel}; next: makepkg -f, then commit and push")


if __name__ == "__main__":
    main()
