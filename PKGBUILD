# Maintainer: Praneeth Ashok Kumar <praneethashok14@gmail.com>
pkgname=drift-browser-git
_name=drift
pkgver=1.0.0.r23.g6935165
pkgrel=1
pkgdesc="Drift: an Arc-inspired browser with web pages by Servo"
arch=('x86_64' 'aarch64')
url="https://github.com/praneethashok14/drift"
license=('MIT')
depends=('fontconfig' 'freetype2' 'mesa' 'alsa-lib' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxrandr' 'libxi' 'gcc-libs' 'glibc')
makedepends=('cargo' 'git' 'clang' 'cmake' 'python')
provides=('drift-browser')
conflicts=('drift-browser')
options=('!lto')
source=("$_name::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_name"
  printf "%s.r%s.g%s" "$(grep -m1 '^version' Cargo.toml | cut -d'"' -f2)" \
    "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$_name"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_name"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

package() {
  cd "$_name"
  install -Dm755 target/release/drift "$pkgdir/usr/bin/drift"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  for s in 16 32 48 64 128 256 512; do
    install -Dm644 "assets/logo/drift-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/drift.png"
  done
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/drift.desktop" <<DESKTOP
[Desktop Entry]
Type=Application
Name=Drift
GenericName=Web Browser
Comment=An Arc-inspired browser
Exec=drift %u
Icon=drift
Terminal=false
Categories=Network;WebBrowser;
MimeType=text/html;x-scheme-handler/http;x-scheme-handler/https;
StartupWMClass=drift
DESKTOP
}
