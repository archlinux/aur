# Note: repository is not public yet
pkgname=bakbak-git
pkgver=1.0.0.r0.g589496a
pkgrel=1
pkgdesc="Offline push-to-talk voice dictation (git)"
arch=('x86_64')
url="https://github.com/pshycodr/bakbak"
license=('GPL-3.0-or-later')
provides=('bakbak')
conflicts=('bakbak')
options=('!strip')
depends=(
  'python'
  'portaudio'
  'libsndfile'
  'wl-clipboard'
  'xclip'
  'wtype'
  'xdotool'
  'libglvnd'
  'libxkbcommon'
  'libxkbcommon-x11'
  'xcb-util-cursor'
  'xcb-util-wm'
  'xcb-util-keysyms'
  'libxcb'
  'dbus'
  'fontconfig'
  'wayland'
)
# base-devel is required for the C++ compiler (g++)
makedepends=('git' 'uv' 'cmake' 'rust' 'base-devel')
install=bakbak.install
source=("$pkgname::git+$url.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd "$pkgname"
  local ver
  if ver=$(git describe --long --tags --abbrev=7 2>/dev/null); then
    printf '%s\n' "$ver" | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
  else
    printf '1.0.0.r%s.g%s\n' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
  fi
}

prepare() {
  local missing_tools=()
  local missing_pkgs=()
  if ! command -v g++ >/dev/null 2>&1 && ! command -v c++ >/dev/null 2>&1; then
    missing_tools+=("C++ compiler (g++)")
    missing_pkgs+=("base-devel")
  fi
  if ! command -v cmake >/dev/null 2>&1; then
    missing_tools+=("cmake")
    missing_pkgs+=("cmake")
  fi
  if ! command -v cargo >/dev/null 2>&1; then
    missing_tools+=("cargo")
    missing_pkgs+=("rust")
  fi
  if ! command -v uv >/dev/null 2>&1; then
    missing_tools+=("uv")
    missing_pkgs+=("uv")
  fi
  if ((${#missing_tools[@]} > 0)); then
    printf 'ERROR: Missing required build tools: %s\n' "${missing_tools[*]}" >&2
    printf 'Install them with:\n  sudo pacman -S --needed %s\n' "${missing_pkgs[*]}" >&2
    return 1
  fi
}

build() {
  cd "$pkgname"
  export UV_PYTHON=/usr/bin/python
  export UV_PYTHON_DOWNLOADS=never
  export CMAKE_ARGS="-DGGML_NATIVE=OFF -DGGML_AVX2=ON -DGGML_FMA=ON -DGGML_F16C=ON"
  export FORCE_CMAKE=1

  if ! uv sync --frozen --no-dev --no-install-project; then
    echo "ERROR: 'uv sync --frozen --no-dev --no-install-project' failed while downloading or compiling Python dependencies (likely network error, missing system library, or native build failure for llama-cpp-python/deepfilterlib)." >&2
    return 1
  fi
}

package() {
  cd "$pkgname"
  install -dm755 "$pkgdir/opt/bakbak" "$pkgdir/usr/bin"
  cp -a src assets pyproject.toml uv.lock .venv "$pkgdir/opt/bakbak/"
  /usr/bin/python -m compileall -q -d /opt/bakbak/src "$pkgdir/opt/bakbak/src"
  /usr/bin/python -m compileall -q -x '/PySide6/scripts/' -d /opt/bakbak/.venv "$pkgdir/opt/bakbak/.venv"

  find "$pkgdir/opt/bakbak/.venv/bin" -maxdepth 1 -type f -exec \
    sed -i "s|$srcdir/$pkgname/.venv|/opt/bakbak/.venv|g" {} +

  if grep -rnF "$srcdir" "$pkgdir/opt/bakbak" >/dev/null 2>&1; then
    echo "ERROR: Build directory path '$srcdir' leaked into $pkgdir/opt/bakbak" >&2
    return 1
  fi

  cat > "$pkgdir/usr/bin/bakbak" <<'WRAPPER'
#!/bin/sh
export PYTHONPATH="/opt/bakbak/src${PYTHONPATH:+:$PYTHONPATH}"
exec /opt/bakbak/.venv/bin/python /opt/bakbak/src/main.py "$@"
WRAPPER
  chmod 755 "$pkgdir/usr/bin/bakbak"

  install -Dm644 packaging/linux/bakbak.desktop "$pkgdir/usr/share/applications/bakbak.desktop"
  for size in 16 24 32 48 64 128 256 512; do
    install -Dm644 "assets/icons/logo-${size}.png" \
      "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/bakbak.png"
  done
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 THIRD_PARTY_NOTICES "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_NOTICES"
}
