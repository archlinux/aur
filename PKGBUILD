# Maintainer: sankity <rifkisani.rs@gmail.com>
pkgname=santhra-git
pkgver=1.0.0.r0.gc4670a9
pkgrel=1
_sherpa_ver=2.0.3
pkgdesc='Offline live captions and translation for system audio (git version)'
arch=('x86_64')
url='https://github.com/sankity/santhra'
license=('GPL-3.0-or-later')
depends=(
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libpipewire'
  'libpulse'
  'libstdc++'
  'libxkbcommon'
)
makedepends=(
  'cargo'
  'clang'
  'cmake'
  'git'
  'pkgconf'
)
optdepends=(
  'libxkbcommon-x11: X11 session support'
  'pipewire: PipeWire audio daemon for system playback capture'
  'pipewire-pulse: per-application stream listing via pactl'
  'wayland: Wayland session support'
  'xdg-desktop-portal: native save dialogs, global shortcuts, and notifications'
)
provides=('santhra')
conflicts=('santhra')
options=('!lto')
source=(
  "${pkgname}::git+${url}.git"
  "https://github.com/k2-fsa/sherpa-onnx/releases/download/v${_sherpa_ver}/sherpa-onnx-v${_sherpa_ver}-linux-x64-static-lib.tar.bz2"
)
noextract=("sherpa-onnx-v${_sherpa_ver}-linux-x64-static-lib.tar.bz2")
sha256sums=(
  'SKIP'
  'f927e695d29b8c7ea3fda97eed215204b210fd57f9faf990a93377bac098ad57'
)

pkgver() {
  cd "${pkgname}"
  if git describe --long --tags --abbrev=7 >/dev/null 2>&1; then
    git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
  else
    printf '1.0.0.r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  fi
}

prepare() {
  cd "${pkgname}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "${pkgname}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export SHERPA_ONNX_ARCHIVE_DIR="$srcdir"
  cargo build --frozen --release \
    -p santhra-desktop \
    -p santhra-cli \
    -p santhra-translate
}

check() {
  cd "${pkgname}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export SHERPA_ONNX_ARCHIVE_DIR="$srcdir"
  cargo test --frozen --release --workspace --exclude santhra-android
}

package() {
  cd "${pkgname}"
  install -Dm755 target/release/santhra-desktop "$pkgdir/usr/bin/santhra-desktop"
  install -Dm755 target/release/santhra-cli "$pkgdir/usr/bin/santhra-cli"
  install -Dm755 target/release/santhra-translate "$pkgdir/usr/lib/santhra/santhra-translate"

  install -Dm644 apps/desktop/com.sankity.santhra.desktop \
    "$pkgdir/usr/share/applications/com.sankity.santhra.desktop"
  install -Dm644 apps/desktop/com.sankity.santhra.metainfo.xml \
    "$pkgdir/usr/share/metainfo/com.sankity.santhra.metainfo.xml"
  install -Dm644 apps/desktop/assets/com.sankity.santhra.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/com.sankity.santhra.svg"
  install -Dm644 apps/desktop/assets/com.sankity.santhra-symbolic.svg \
    "$pkgdir/usr/share/icons/hicolor/symbolic/apps/com.sankity.santhra-symbolic.svg"
  for size in 128 256 512; do
    install -Dm644 "apps/desktop/assets/icons/${size}x${size}/com.sankity.santhra.png" \
      "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/com.sankity.santhra.png"
  done

  install -Dm644 THIRD_PARTY_LICENSES.md \
    "$pkgdir/usr/share/licenses/${pkgname}/THIRD_PARTY_LICENSES.md"
}
