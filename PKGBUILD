# Maintainer: Adiker <https://github.com/Adiker>

pkgname=mobarust-git
pkgver=0.3.1.r0.g8266e55
pkgrel=2
pkgdesc='Terminal and remote sessions over SSH, SFTP, RDP and VNC (git version)'
arch=('x86_64' 'aarch64')
url='https://github.com/OthmaneBlial/MobaRust'
license=('Apache-2.0')
depends=(
  'cairo'
  'dbus'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libcrypto-awslc'
  'libgcc'
  'libsoup3'
  'wayland'
  'webkit2gtk-4.1'
  'zlib'
)
makedepends=(
  'cargo'
  'cmake'
  'git'
  'nodejs'
  'openssl'
  'pkgconf'
  'pnpm'
)
optdepends=(
  'mosh: terminals that survive a change of network'
  'org.freedesktop.secrets: saved passwords in the system keychain'
)
provides=('mobarust')
conflicts=('mobarust')
options=('!lto')
source=(
  "mobarust::git+$url.git"
  'MobaRust.desktop'
)
sha256sums=(
  'SKIP'
  'a19c2da5d1b9ffa0201a7eb78fa90e51bc2dd54ce7faabb32bd6433d74f39961'
)

pkgver() {
  cd mobarust
  git describe --tags --long --match 'v[0-9]*' --abbrev=7 |
    sed -E 's/^v//;s/-([0-9]+)-g([0-9a-f]+)$/.r\1.g\2/;s/-/./g'
}

prepare() {
  cd mobarust
  export RUSTUP_TOOLCHAIN=stable
  local target
  target="$(rustc -vV | sed -n 's/host: //p')"

  cargo fetch --locked --target "$target"
  cargo fetch --locked --target "$target" --manifest-path tools/vnc-helper/Cargo.toml
  cargo fetch --locked --target "$target" --manifest-path tools/rdp-helper/Cargo.toml
  pnpm --dir apps/desktop install --frozen-lockfile --ignore-scripts --config.strict-dep-builds=false
}

build() {
  cd mobarust
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR="$srcdir/mobarust/target"

  pnpm --dir apps/desktop build

  cargo build --frozen --release --manifest-path tools/vnc-helper/Cargo.toml
  cargo build --frozen --release --manifest-path tools/rdp-helper/Cargo.toml

  install -Dm755 target/release/mobarust-vnc-helper \
    apps/desktop/src-tauri/helpers/mobarust-vnc-helper
  install -Dm755 target/release/mobarust-rdp-helper \
    apps/desktop/src-tauri/helpers/mobarust-rdp-helper

  cargo build --frozen --release -p mobarust --features tauri/custom-protocol
}

package() {
  cd mobarust

  install -Dm755 target/release/mobarust "$pkgdir/usr/bin/mobarust"
  install -Dm755 apps/desktop/src-tauri/helpers/mobarust-rdp-helper \
    "$pkgdir/usr/lib/MobaRust/helpers/mobarust-rdp-helper"
  install -Dm755 apps/desktop/src-tauri/helpers/mobarust-vnc-helper \
    "$pkgdir/usr/lib/MobaRust/helpers/mobarust-vnc-helper"
  install -Dm644 LICENSE "$pkgdir/usr/lib/MobaRust/LICENSE"
  install -Dm644 NOTICE "$pkgdir/usr/lib/MobaRust/NOTICE"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 NOTICE "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
  install -Dm644 "$srcdir/MobaRust.desktop" \
    "$pkgdir/usr/share/applications/MobaRust.desktop"
  install -Dm644 apps/desktop/src-tauri/icons/icon.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/mobarust.svg"
  install -Dm644 apps/desktop/src-tauri/icons/icon.png \
    "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/mobarust.png"
}
