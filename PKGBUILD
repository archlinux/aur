# Maintainer: Paulo Fino <somepaulo>
pkgname=ushi-git
pkgver=1.8.1.r1.gd7c3def
pkgrel=1
pkgdesc='Local speech-to-text and transcription workspace'
arch=('x86_64')
url='https://github.com/raliev/ushi'
license=('MIT')
depends=('electron44' 'ffmpeg' 'glibc' 'hicolor-icon-theme' 'libgcc' 'libgomp' 'libstdc++' 'portaudio' 'xdg-utils')
makedepends=('git' 'uv')
optdepends=('yt-dlp: download YouTube videos and streams in the batch queue')
provides=('ushi')
conflicts=('ushi')
options=('!strip' '!debug')

# Match upstream's Python 3.12 ABI while keeping the runtime independent of system Python.
_python_version=3.12.16
_python_release=20261026
_python_archive="cpython-${_python_version}+${_python_release}-x86_64-unknown-linux-gnu-install_only_stripped.tar.gz"
source=("ushi::git+$url.git"
        "$_python_archive::https://github.com/astral-sh/python-build-standalone/releases/download/$_python_release/${_python_archive/+/%2B}")
sha256sums=('SKIP'
            'ce4f6d0a6cfdb3bed6e44c2f9affd85943c76a42e25ad3a259002f31d6fb8a20')

pkgver() {
  cd "$srcdir/ushi"
  local version
  if version=$(git describe --long --tags --match 'v[0-9]*' --abbrev=7 2>/dev/null); then
    printf '%s\n' "${version#v}" | sed -E 's/-([0-9]+)-g([[:xdigit:]]+)$/\.r\1.g\2/'
  else
    printf '0.r%s.g%s\n' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  fi
}

build() {
  cd "$srcdir/ushi"
  local stage="$srcdir/ushi-stage"
  local python="$stage/build/python/bin/python3"
  local site_packages

  rm -rf "$stage"
  install -d "$stage/app" "$stage/build"
  install -m644 app/{main.js,package.json,splash.html,splash-logo.jpg} "$stage/app/"
  # The system Electron can report isPackaged=true while resourcesPath still
  # points into Electron's own installation. Resolve Ushi's paths from its app.
  patch --batch --fuzz=0 "$stage/app/main.js" <<'PATCH'
--- main.js
+++ main.js
@@ -21,11 +21,9 @@
 
 const IS_MAC = process.platform === 'darwin';
 const IS_WIN = process.platform === 'win32';
-const RES = app.isPackaged ? process.resourcesPath : path.resolve(__dirname, '..', 'build');
-const SRC = app.isPackaged ? path.join(RES, 'voice-rec') : path.resolve(__dirname, '..');
-// python-build-standalone layout: python.exe at the top on Windows, bin/python3 elsewhere.
-const BUNDLED_PYTHON = IS_WIN ? path.join(RES, 'python', 'python.exe') : path.join(RES, 'python', 'bin', 'python3');
-const PYTHON = app.isPackaged ? BUNDLED_PYTHON : (process.env.VOICE_REC_PYTHON || BUNDLED_PYTHON);
+const SRC = path.resolve(__dirname, '..');
+const RES = path.join(SRC, 'build');
+const PYTHON = path.join(RES, 'python', 'bin', 'python3');
 const BUNDLED_MODELS = path.join(RES, 'models');
 // The app was called "Voice Rec": an existing install keeps its config, recordings and models there.
 const LEGACY_USER_DATA = path.join(app.getPath('appData'), 'Voice Rec');
PATCH

  cp -a "$srcdir/python" "$stage/build/python"
  site_packages=$("$python" -I -c 'import sysconfig; print(sysconfig.get_path("purelib"))')

  # Ushi finds the system FFmpeg and yt-dlp on PATH. Keep the upstream
  # requirements for the Python backend and use the CPU PyTorch wheels.
  sed -E '/^(yt-dlp|imageio-ffmpeg)\b/d' packaging/requirements-linux.txt > "$stage/requirements.txt"
  uv --no-config --no-progress pip install --python "$python" --target "$site_packages" \
    --link-mode copy --only-binary :all: --torch-backend cpu \
    -r "$stage/requirements.txt" torch torchaudio torchvision
  rm "$stage/requirements.txt"

  # These wheel entry points contain build-time paths. Ushi runs its own
  # scripts directly through the interpreter and uses Arch's external tools.
  rm -rf "$site_packages/bin"
  rm -f "$stage/build/python"/bin/pip{,3,3.12}
  install -m644 ./*.py "$stage/"
  cp -a web templates "$stage/"
  "$python" -I -m compileall -q -s "$stage" -p /usr/lib/ushi "$stage"/*.py
}

check() {
  local stage="$srcdir/ushi-stage"
  local test_data
  test_data=$(mktemp -d "$srcdir/ushi-test.XXXXXXXX")
  (
    trap 'rm -rf "$test_data"' EXIT
    cd "$stage"
    VOICE_REC_DATA="$test_data" PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 \
      HF_HOME="$test_data/hf" TORCH_HOME="$test_data/torch" \
      "$stage/build/python/bin/python3" -E -B -s - <<'PY'
import cv2, easyocr, faster_whisper, onnx_asr, onnxruntime
import silero_vad, sounddevice, speechbrain, torch, torchaudio, torchvision
import transformers, uvicorn
import main, server

assert torch.version.cuda is None and torch.version.hip is None
routes = {getattr(route, "path", None) for route in server.app.routes}
assert {"/api/status", "/api/folders"} <= routes
PY
  )
}

package() {
  local dest="$pkgdir/usr/lib/ushi"
  install -d "$dest"
  cp -a "$srcdir/ushi-stage/." "$dest/"
  install -Dm644 "$srcdir/ushi/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  local icon="$srcdir/ushi/app/build/icon.png"
  local icon_theme="$pkgdir/usr/share/icons/hicolor"
  install -Dm644 "$icon" "$icon_theme/512x512@2/apps/ushi.png"
  "$srcdir/ushi-stage/build/python/bin/python3" -I - "$icon" "$icon_theme" <<'PY'
from pathlib import Path
import sys

from PIL import Image

icon_theme = Path(sys.argv[2])
with Image.open(sys.argv[1]) as icon:
    for size in (48, 256, 512):
        output = icon_theme / f"{size}x{size}" / "apps" / "ushi.png"
        output.parent.mkdir(parents=True, exist_ok=True)
        icon.resize((size, size), Image.Resampling.LANCZOS).save(output)
PY

  install -d "$pkgdir/usr/bin" "$pkgdir/usr/share/applications"
  cat > "$pkgdir/usr/bin/ushi" <<'SH'
#!/bin/sh
export PYTHONDONTWRITEBYTECODE=1
exec /usr/bin/electron44 --class=ushi /usr/lib/ushi/app "$@"
SH
  chmod 755 "$pkgdir/usr/bin/ushi"

  cat > "$pkgdir/usr/share/applications/ushi.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=Ushi
Comment=Transcribe speech, audio and video
Exec=ushi
Icon=ushi
Terminal=false
Categories=AudioVideo;Audio;
StartupWMClass=ushi
DESKTOP
}
