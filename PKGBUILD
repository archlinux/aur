# Maintainer: Paco Navarrete <paco.j.navarrete@gmail.com>

pkgname=kagan
pkgver=0.21.0
pkgrel=1
pkgdesc='Desktop app for coding with agents'
arch=('x86_64' 'aarch64')
url='https://kagan.sh/'
license=('Apache-2.0')
depends=('webkit2gtk-4.1' 'libxkbcommon-x11' 'hicolor-icon-theme')
makedepends=('rust' 'git' 'pkgconf' 'fontconfig' 'wayland' 'libx11' 'libxcb' 'openssl' 'zstd' 'alsa-lib' 'vulkan-icd-loader' 'gtk3' 'webkit2gtk-4.1' 'libxkbcommon-x11')
conflicts=('kagan-bin' 'kagan-appimage')
# makepkg's -flto=auto leaves quickjs-jit-macro's dylib with an undefined JS_Eval,
# and quickjs-jit then fails with "can't find crate for rquickjs_macro".
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::https://github.com/kagan-sh/kagan/archive/v$pkgver.tar.gz")
sha256sums=('909539de7f9a034ba53cd24c6cccb835e8bd267869c842c99c9280c2823f9b58')

build() {
  cd "$pkgname-$pkgver"
  cargo build --release -p kg --locked
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/kg "$pkgdir/usr/bin/kg"
  install -Dm644 assets/THIRD-PARTY-NOTICES.txt "$pkgdir/usr/lib/kg/THIRD-PARTY-NOTICES.txt"
  local size
  for size in 32 128 256 512 1024; do
    install -Dm644 "assets/brand/png/kagan-app-icon-$size.png" \
      "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/kg.png"
  done
  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/kg.desktop" <<'EOF'
[Desktop Entry]
Categories=
Comment=kagan
Exec=kg 
Icon=kg
Name=kagan
Terminal=false
Type=Application
EOF
}
