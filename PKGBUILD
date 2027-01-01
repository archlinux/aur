# Maintainer: Mateo Grgic <mateo.grgic@gmail.com>

pkgname=proofread
pkgver=0.3.10
pkgrel=1
pkgdesc="Local-first desktop proofreader with linters, local LLM and analytics"
arch=('x86_64' 'aarch64')
url="https://github.com/matey-0/proofread"
license=('MIT')
depends=('gtk3' 'webkit2gtk-4.1' 'librsvg' 'hicolor-icon-theme')
optdepends=('vale: extra UK English style rules')
makedepends=('cargo' 'nodejs' 'pnpm')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('cf73d1fa40218f9373bc82123e0ffc23c3c6d0233c211ea2b9b11314aaeb6f18')

prepare() {
  cd "$pkgname-$pkgver"
  pnpm install --frozen-lockfile
  cargo fetch --locked --manifest-path src-tauri/Cargo.toml \
    --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  pnpm tauri build --no-bundle
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "${CARGO_TARGET_DIR:-src-tauri/target}/release/proofread" \
  "$pkgdir/usr/bin/proofread"
  install -Dm644 "packaging/proofread.desktop" \
    "$pkgdir/usr/share/applications/proofread.desktop"
  install -Dm644 "src-tauri/icons/32x32.png" \
    "$pkgdir/usr/share/icons/hicolor/32x32/apps/proofread.png"
  install -Dm644 "src-tauri/icons/128x128.png" \
    "$pkgdir/usr/share/icons/hicolor/128x128/apps/proofread.png"
  install -Dm644 "src-tauri/icons/128x128@2x.png" \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/proofread.png"
  install -Dm644 "src-tauri/icons/icon.png" \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/proofread.png"
  install -Dm644 "LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

