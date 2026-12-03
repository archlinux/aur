# Maintainer: Coraline Shuryn <coraline.shuryn@gmail.com>
pkgname=backplane
pkgver=0.16.5
pkgrel=1
pkgdesc="Agentic hardware development workspace with live KiCad viewers"
arch=('x86_64' 'aarch64')
url="https://github.com/BackplaneWorks/Backplane"
license=('MIT')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'cairo'
  'dbus'
  'expat'
  'glibc'
  'glib2'
  'hicolor-icon-theme'
  'icu'
  'libcups'
  'libgcc'
  'libstdc++'
  'libx11'
  'libxcb'
  'libxcomposite'
  'libxdamage'
  'libxext'
  'libxfixes'
  'libxkbcommon'
  'libxkbcommon-x11'
  'libxrandr'
  'mesa'
  'nspr'
  'nss'
  'opencascade'
  'pango'
  'systemd-libs'
  'vulkan-icd-loader'
)
makedepends=(
  'bun'
  'cargo'
  'clang'
  'cmake'
  'git'
  'ninja'
  'python'
)
optdepends=(
  'chromium: browser automation for the Browser tab fallback'
  'freecad: fallback STEP meshing and .FCStd mechanical files'
  'git: thread worktrees, checkpoints, and commits'
  'kicad: ERC, DRC, exports, and embedded editor integration'
  'python-shapely: KiStack layout-placement scripts'
  'tailscale: reach your hub from other devices'
)
options=('!lto' '!strip')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('651bf5bf4c33eb0019c586afd7d1cfa6ef1000de1d0811a08fbd138616913ec5')

prepare() {
  cd "$srcdir/Backplane-$pkgver"

  export RUSTUP_TOOLCHAIN="${RUSTUP_TOOLCHAIN:-stable}"
  local host_target
  host_target="$(rustc -vV | sed -n 's/host: //p')"

  local crate
  for crate in native/host native/gpui native/guard native/voice; do
    cargo fetch --locked --target "$host_target" --manifest-path "$crate/Cargo.toml"
  done

  (cd tools/browser && bun install --frozen-lockfile)

  # Prevent bun build --compile from embedding $srcdir in CJS __dirname/__filename wrappers
  python3 - <<'PY'
import glob, re
hdr = 'var __dirname="/opt/backplane",__filename="/opt/backplane/backplane-browser";\n'
for p in glob.glob("tools/browser/node_modules/playwright-core/lib/*.js"):
    with open(p, encoding="utf-8") as f:
        s = f.read()
    if not s.startswith("var __dirname=") and not re.search(r'\bvar\s+__dirname\b', s):
        with open(p, "w", encoding="utf-8") as f:
            f.write(hdr + s)
PY

  # Stamp release version into Cargo manifests (matches .github/workflows/release.yml)
  python3 - "$pkgver" native/host/Cargo.toml native/gpui/Cargo.toml native/guard/Cargo.toml <<'PY'
import re, sys
v = sys.argv[1]
for p in sys.argv[2:]:
    with open(p, encoding="utf-8") as f:
        s = f.read()
    t = re.sub(r'(?m)^version = ".*"$', f'version = "{v}"', s, count=1)
    assert t != s or f'version = "{v}"' in s, p
    with open(p, "w", encoding="utf-8") as f:
        f.write(t)
PY

  # Resolve the tag's commit SHA for BACKPLANE_COMMIT and /opt/backplane/COMMIT
  if [ ! -s "$srcdir/COMMIT" ]; then
    local commit
    commit="$(git ls-remote --tags "$url.git" "refs/tags/v$pkgver^{}" "refs/tags/v$pkgver" 2>/dev/null \
      | awk '/\^\{\}$/ {print $1; found=1; exit} !first {first=$1} END {if (!found && first) print first}')"
    printf '%s\n' "${commit:-v$pkgver}" > "$srcdir/COMMIT"
  fi

  # Pre-download the pinned CEF minimal archive for cef-dll-sys so build() runs offline
  python3 - "$srcdir/cef" "$CARCH" native/gpui/Cargo.lock <<'PY'
import hashlib, json, os, re, shutil, sys, tarfile, urllib.request

cef_root, carch, lock_path = sys.argv[1:4]
lock = open(lock_path, encoding="utf-8").read()
m = re.search(r'name = "cef-dll-sys"\s+version = "([^"]+)"', lock)
if not m:
    raise SystemExit("cef-dll-sys version not found in Cargo.lock")
pkg_ver = m.group(1)
cef_ver = pkg_ver.split("+", 1)[1] if "+" in pkg_ver else pkg_ver

plat_key, dir_name = ("linuxarm64", "cef_linux_aarch64") if carch == "aarch64" else ("linux64", "cef_linux_x86_64")
dest = os.path.join(cef_root, cef_ver, dir_name)
if os.path.isfile(os.path.join(dest, "archive.json")):
    sys.exit(0)

cdn = os.environ.get("CEF_DOWNLOAD_URL", "https://cef-builds.spotifycdn.com").rstrip("/")
with urllib.request.urlopen(f"{cdn}/index.json", timeout=60) as r:
    idx = json.load(r)

ver_obj = next((v for v in idx[plat_key]["versions"] if v["cef_version"].startswith(cef_ver + "+")), None)
if not ver_obj:
    raise SystemExit(f"CEF {cef_ver} for {plat_key} not found in index.json")
file_obj = next((f for f in ver_obj["files"] if f["type"] == "minimal"), None)
if not file_obj:
    raise SystemExit(f"CEF {cef_ver} minimal archive not found")

name, sha1_want = file_obj["name"], file_obj["sha1"]
os.makedirs(os.path.join(cef_root, cef_ver), exist_ok=True)
archive = os.path.join(cef_root, cef_ver, name)
url = f"{cdn}/{name.replace('+', '%2B')}"
with urllib.request.urlopen(url, timeout=600) as r, open(archive + ".part", "wb") as out:
    h = hashlib.sha1()
    while chunk := r.read(1 << 20):
        h.update(chunk)
        out.write(chunk)
if h.hexdigest() != sha1_want:
    os.remove(archive + ".part")
    raise SystemExit(f"SHA1 mismatch for {name}: got {h.hexdigest()}, expected {sha1_want}")
os.replace(archive + ".part", archive)

unpack = dest + ".unpack"
shutil.rmtree(dest, ignore_errors=True)
shutil.rmtree(unpack, ignore_errors=True)
os.makedirs(dest, exist_ok=True)
os.makedirs(unpack, exist_ok=True)
with tarfile.open(archive, "r:bz2") as tf:
    tf.extractall(unpack)
os.remove(archive)

top = os.path.join(unpack, os.listdir(unpack)[0])
for sub in ("Release", "Resources"):
    sd = os.path.join(top, sub)
    for item in os.listdir(sd):
        shutil.move(os.path.join(sd, item), os.path.join(dest, item))
for item in ("CMakeLists.txt", "cmake", "include", "libcef_dll", "CREDITS.html"):
    shutil.move(os.path.join(top, item), os.path.join(dest, item))

with open(os.path.join(dest, "archive.json"), "w", encoding="utf-8") as f:
    json.dump(file_obj, f)

shutil.rmtree(unpack)
PY
}

build() {
  cd "$srcdir/Backplane-$pkgver"

  export RUSTUP_TOOLCHAIN="${RUSTUP_TOOLCHAIN:-stable}"
  export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir=/usr/src/debug/$pkgname"
  export CEF_PATH="$srcdir/cef"
  export BACKPLANE_COMMIT
  BACKPLANE_COMMIT="$(cut -c1-7 "$srcdir/COMMIT")"

  cargo build --offline --release --manifest-path native/host/Cargo.toml --bin backplane-hub
  cargo build --offline --release --manifest-path native/gpui/Cargo.toml --features cef
  cargo build --offline --release --manifest-path native/guard/Cargo.toml
  cargo build --offline --release --manifest-path native/voice/Cargo.toml --bin backplane-voice

  mkdir -p dist
  (cd tools/browser && bun build.ts "$PWD/../../dist/backplane-browser")

  XDG_CACHE_HOME="$srcdir/cache" sh scripts/build-step2glb.sh dist/backplane-step2glb
}

check() {
  cd "$srcdir/Backplane-$pkgver"

  python3 scripts/kistack.py verify
  ./native/host/target/release/backplane-hub --version
  ./native/guard/target/release/backplane --version
  ./dist/backplane-browser --help >/dev/null 2>&1
  local rc=0
  ./dist/backplane-step2glb >/dev/null 2>&1 || rc=$?
  [ "$rc" -eq 2 ]
  readelf -d native/gpui/target/release/backplane-gpui | grep -q 'NEEDED.*\[libcef\.so\]'
  readelf -d native/gpui/target/release/backplane-gpui | grep -Eq '(RUNPATH|RPATH).*\$ORIGIN'
}

package() {
  cd "$srcdir/Backplane-$pkgver"

  install -d "$pkgdir/opt/backplane" "$pkgdir/usr/bin"

  install -m755 native/host/target/release/backplane-hub "$pkgdir/opt/backplane/backplane-hub"
  install -m755 native/gpui/target/release/backplane-gpui "$pkgdir/opt/backplane/backplane-gpui"
  install -m755 native/guard/target/release/backplane "$pkgdir/opt/backplane/backplane"
  install -m755 native/voice/target/release/backplane-voice "$pkgdir/opt/backplane/backplane-voice"
  install -m644 native/voice/vad/silero_vad.onnx "$pkgdir/opt/backplane/silero_vad.onnx"

  # Do not strip backplane-browser (bun build --compile appends the JS bundle to the ELF)
  install -m755 dist/backplane-browser "$pkgdir/opt/backplane/backplane-browser"
  install -m755 dist/backplane-step2glb "$pkgdir/opt/backplane/backplane-step2glb"
  strip --strip-unneeded "$pkgdir/opt/backplane/backplane-step2glb"

  local cef_dir
  cef_dir="$(dirname "$(find "$srcdir/cef" -name libcef.so | head -n 1)")"
  local f
  for f in libcef.so libvk_swiftshader.so libvulkan.so.1; do
    if [ -f "$cef_dir/$f" ]; then
      install -m755 "$cef_dir/$f" "$pkgdir/opt/backplane/$f"
      strip --strip-unneeded "$pkgdir/opt/backplane/$f"
    fi
  done

  for f in resources.pak chrome_100_percent.pak chrome_200_percent.pak icudtl.dat v8_context_snapshot.bin vk_swiftshader_icd.json; do
    if [ -f "$cef_dir/$f" ]; then
      install -m644 "$cef_dir/$f" "$pkgdir/opt/backplane/$f"
    fi
  done

  install -d "$pkgdir/opt/backplane/locales"
  install -m644 "$cef_dir"/locales/*.pak "$pkgdir/opt/backplane/locales/"

  cp -a assets "$pkgdir/opt/backplane/assets"
  python3 scripts/kistack.py build "$pkgdir/opt/backplane/kistack"
  install -m644 "$srcdir/COMMIT" "$pkgdir/opt/backplane/COMMIT"

  # Third-party notices shown in Settings -> About
  local lic="$pkgdir/opt/backplane/licenses"
  install -Dm644 deploy/licenses/README.md "$lic/README.md"
  install -Dm644 LICENSE "$lic/LICENSE"
  local d
  for d in altiumsharp bun icons silero-vad voice-engine; do
    install -d "$lic/$d"
    install -m644 deploy/licenses/$d/* "$lic/$d/"
  done
  install -Dm644 deploy/licenses/cef/LICENSE.txt "$lic/cef/LICENSE.txt"
  install -Dm644 "$cef_dir/CREDITS.html" "$lic/cef/CREDITS.html"
  install -Dm644 tools/browser/node_modules/playwright-core/LICENSE "$lic/playwright-core/LICENSE"
  install -Dm644 tools/browser/node_modules/playwright-core/NOTICE "$lic/playwright-core/NOTICE"
  install -Dm644 tools/browser/node_modules/playwright-core/ThirdPartyNotices.txt "$lic/playwright-core/ThirdPartyNotices.txt"
  install -Dm644 assets/fonts/jetbrains-mono/OFL.txt "$lic/fonts/OFL.txt"
  install -Dm644 assets/fonts/SPLEEN-LICENSE "$lic/fonts/SPLEEN-LICENSE"
  install -Dm644 assets/fonts/noto-sans-cjk-jp/OFL.txt "$lic/fonts/noto-sans-cjk-jp/OFL.txt"
  install -Dm644 assets/fonts/noto-sans-cjk-jp/SOURCE.txt "$lic/fonts/noto-sans-cjk-jp/SOURCE.txt"
  install -Dm644 native/host/src/kicad/strokefont_cjk.LICENSE "$lic/fonts/strokefont-cjk/strokefont_cjk.LICENSE"
  install -Dm644 assets/providers/NOTICE.md "$lic/icons/simple-icons.md"
  install -Dm644 native/gpui/vendor/gpui/LICENSE-APACHE "$lic/gpui/LICENSE-APACHE"
  install -Dm644 native/gpui/vendor/gpui/PATCH.md "$lic/gpui/PATCH.md"

  # Wrappers disable built-in self-update (pacman manages package updates)
  printf '#!/bin/sh\nBACKPLANE_NO_UPDATE=1 exec /opt/backplane/backplane "$@"\n' > "$pkgdir/usr/bin/backplane"
  printf '#!/bin/sh\nBACKPLANE_NO_UPDATE=1 exec /opt/backplane/backplane-gpui "$@"\n' > "$pkgdir/usr/bin/backplane-app"
  chmod 755 "$pkgdir/usr/bin/backplane" "$pkgdir/usr/bin/backplane-app"

  cat > "$srcdir/backplane.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=Backplane
Comment=Agentic hardware development
Exec=backplane-app %u
Icon=backplane-desktop
Terminal=false
Categories=Development;Electronics;
StartupWMClass=backplane
MimeType=x-scheme-handler/backplane;
DESKTOP
  install -Dm644 "$srcdir/backplane.desktop" "$pkgdir/usr/share/applications/backplane.desktop"

  local icon_dir="$pkgdir/opt/backplane/assets/icon"
  install -Dm644 "$icon_dir/backplane-desktop.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/backplane-desktop.svg"
  local sz
  for sz in 64 128 256 512; do
    install -Dm644 "$icon_dir/backplane-desktop-$sz.png" "$pkgdir/usr/share/icons/hicolor/${sz}x${sz}/apps/backplane-desktop.png"
  done

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
