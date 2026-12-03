pkgname=legion-gui
pkgver=0.8.1
pkgrel=1
epoch=2
pkgdesc="Legion GUI (Sparta successor), ported from Kali Linux for Arch Linux"
arch=("any")
url="https://gitlab.com/kalilinux/packages/legion"
license=("GPL-3.0-only")
backup=("etc/legion.conf")
depends=("python" "polkit" "nmap" "xdg-utils" "python-colorama" "python-pandas" "python-requests" "python-rich" "python-sqlalchemy" "python-termcolor" "python-urllib3" "chromium" "xorg-server-xvfb" "curl" "nikto" "whatweb" "wpscan" "hydra" "gobuster" "feroxbuster-bin" "nuclei-bin" "httpx-bin" "ffuf" "katana-bin" "dirb" "smtp-user-enum-git" "perl")
optdepends=("dirsearch: Alternative web content discovery tool")
makedepends=("git" "patch")
source=("git+https://gitlab.com/kalilinux/packages/legion.git#commit=a21c3975776955b8252dddd69947b7a30690a345" "eyewitness::git+https://github.com/RedSiege/EyeWitness.git#commit=c3286fb71406e0b55b85a7c38dac76ee50b0f955" "legion-gui.desktop" "legion-gui-launcher")
sha256sums=(
  "SKIP"
  "SKIP"
  "b5633c72b9cd2071694e6af6fb7d26acfba21893fbaf906947ffccfac553b621"
  "b5727d2c347ebe87556eb3f7547a1a0282df23904959c21ea278b42daf5ad111"
  "892bbcf9acf1865d1733b29d29af66ee5598aca0b67458ed655260cfda20d927"
  "b4b21942ef72dd185cd74fd72fe94e7d29285c95182df4e7495dded9e7139835"
)


depends+=(
  "python-flask"
  "python-flask-sock"
  "python-werkzeug"
  "python-psutil"
  "python-gitpython"
  "python-keyring"
  "python-selenium"
  "python-webdriver-manager"
  "python-markupsafe"
  "python-pipx"
  "python-jinja"
  "python-chardet"
  "python-shodan"
  "python-ipy"
  "python-netaddr"
  "python-rapidfuzz"
  "python-pyvirtualdisplay"
  "python-argcomplete"
)

makedepends+=(
  "python-build"
  "python-installer"
  "python-wheel"
  "python-setuptools"
  "python-packaging"
)

source+=(
  "https://files.pythonhosted.org/packages/source/p/pyexploitdb/pyexploitdb-0.3.50.tar.gz"
  "https://files.pythonhosted.org/packages/source/p/pyShodan/pyShodan-0.2.16.tar.gz"
)

prepare() {
  cd "$srcdir/legion"

  python - <<'PKALISERIES'
from pathlib import Path
import shlex
import re
import subprocess

directory = Path("debian/patches").resolve()
series = directory / "series"

if not series.is_file():
    raise RuntimeError("Missing Kali patch series")

for line in series.read_text().splitlines():
    fields = shlex.split(line, comments=True)
    if not fields:
        continue

    name, *options = fields
    patch = (directory / name).resolve()

    if not patch.is_relative_to(directory) or not patch.is_file():
        raise RuntimeError(f"Invalid patch: {name}")

    strip = "-p1"

    if options:
        if len(options) == 1 and re.fullmatch(r"-p[0-9]+", options[0]):
            strip = options[0]
        elif len(options) == 2 and options[0] == "-p" and options[1].isdigit():
            strip = "-p" + options[1]
        else:
            raise RuntimeError(f"Unsupported patch options: {options}")

    print(f"Applying Kali patch: {name}", flush=True)

    subprocess.run(
        ["patch", "--batch", "--forward", "--fuzz=0", strip, "-i", str(patch)],
        check=True,
    )
PKALISERIES

  python - <<'PARCHQT'
from pathlib import Path
import re

p = Path("legion.py")
s = p.read_text()

old = "from PyQt6.QtWidgets import QMessageBox"

if s.count(old) == 1:
    assert len(re.findall(r"\bQMessageBox\b", s)) == 1
    s = s.replace(old + "\n", "", 1)
    compile(s, str(p), "exec")
    p.write_text(s)
elif "QMessageBox" in s:
    raise RuntimeError("Unexpected QMessageBox usage")

print("Unused Qt import removed")
PARCHQT
}


build() {
  mkdir -p "$srcdir/vendor-wheels"

  python -m build --wheel --no-isolation \
    --outdir "$srcdir/vendor-wheels" \
    "$srcdir/pyexploitdb-0.3.50"

  python -m build --wheel --no-isolation \
    --outdir "$srcdir/vendor-wheels" \
    "$srcdir/pyShodan-0.2.16"
}

package() {
  cd "$srcdir/legion"

  local dest="$pkgdir/usr/share/legion"
  install -d "$dest"

  cp -a app db images parsers scripts utilities \
    wordlists plugins pipettes "$dest/"

  install -m644 CHANGELOG.txt LICENSE legion.py \
    utilities.py "$dest/"

  install -Dm644 legion.conf "$pkgdir/etc/legion.conf"
  ln -s /etc/legion.conf "$dest/legion.conf"

  install -Dm755 "$srcdir/legion-gui-launcher" \
    "$pkgdir/usr/bin/legion-gui"

  install -Dm644 "$srcdir/legion-gui.desktop" \
    "$pkgdir/usr/share/applications/legion-gui.desktop"

  install -Dm644 images/icons/Legion-N_128x128.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/legion-gui.svg"

  local stage
  stage="$(mktemp -d "$srcdir/vendor-stage.XXXXXX")"

  python -m installer \
    --destdir="$stage" \
    --prefix=/usr \
    --no-compile-bytecode \
    --validate-record all \
    "$srcdir/vendor-wheels/"*.whl

  local libdir
  libdir="$(find "$stage" -type d -name site-packages -print -quit)"
  test -n "$libdir"

  install -d "$dest/vendor"
  cp -a "$libdir/." "$dest/vendor/"

  install -d "$dest/eyewitness"
  cp -a "$srcdir/eyewitness/Python" "$dest/eyewitness/"
  cp -a "$srcdir/eyewitness/setup" "$dest/eyewitness/"

  if test -f "$srcdir/eyewitness/LICENSE"; then
    install -m644 "$srcdir/eyewitness/LICENSE" "$dest/eyewitness/"
  fi

  cat > "$pkgdir/usr/bin/eyewitness" <<'WRAP'
#!/usr/bin/env bash
set -euo pipefail
exec /usr/bin/python3 /usr/share/legion/eyewitness/Python/EyeWitness.py "$@"
WRAP

  chmod 755 "$pkgdir/usr/bin/eyewitness"

  find "$dest/scripts" -maxdepth 1 -type f \
    -exec chmod 755 {} +

  find "$dest" -type d -name "__pycache__" \
    -prune -exec rm -rf {} +

  find "$dest" -type f -name "*.pyc" -delete
}
