# Maintainer: Kaarel <github.com/kaareloun>
# Builds rove from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-rove
_app=rove
pkgver=0.13.2
pkgrel=1
_cef=158.0.7-1
pkgdesc="Chromium browser that blocks ads and cookie banners, and that AI apps can use over MCP"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('alsa-lib' 'at-spi2-core' 'dbus' 'expat' 'fontconfig' 'gcc-libs' 'glib2' 'glibc' 'hicolor-icon-theme' 'libpulse'
  'libx11' 'libxcb' 'libxcomposite' 'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon' 'libxrandr' 'mesa' 'nspr' 'nss'
  'systemd-libs')
makedepends=('cargo')
options=('!strip')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz"
  "$url/releases/download/rove-cef-$_cef/rove-cef-$_cef-x86_64.tar.xz")
sha256sums=('d8de34887b07daad563fcf01c725bd4401e004514cc7df93c951a56108ef357d'
            '6378c4cb778a9af46384bfb98e373c8e3147c4e1789c5ad4d731750fcb917d00')

prepare() {
  cd "soroi-desktop-$_app-v$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "soroi-desktop-$_app-v$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export CEF_PATH="$srcdir/rove-cef"
  cargo build --frozen --release -p "$_app"
}

check() {
  cd "soroi-desktop-$_app-v$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export CEF_PATH="$srcdir/rove-cef"
  cargo test --frozen -p "$_app"
}

package() {
  cd "soroi-desktop-$_app-v$pkgver"
  install -Dm755 target/release/rove "$pkgdir/usr/bin/rove"
  install -d "$pkgdir/usr/lib/rove"
  cp -r "$srcdir/rove-cef/." "$pkgdir/usr/lib/rove/"
  chmod 4755 "$pkgdir/usr/lib/rove/chrome-sandbox"
  install -Dm644 apps/rove/assets/rove.desktop "$pkgdir/usr/share/applications/rove.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/rove/assets/icons/rove-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/rove.png"
  done
  install -Dm644 apps/rove/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/rove.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/rove/assets/icons/rove-256.png "$pkgdir/usr/share/pixmaps/rove.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/rove/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
