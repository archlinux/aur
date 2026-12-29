# Maintainer: mtnezm <https://aur.archlinux.org/account/mtnezm>

pkgname=quorate
pkgver=0.3.0
pkgrel=2
pkgdesc="Desktop client for Proxmox VE clusters"
arch=('x86_64')
url="https://github.com/mtnezm/quorate"
license=('MIT')
depends=(
  'dbus'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libayatana-appindicator'
  'libgcc'
  'webkit2gtk-4.1'
)
makedepends=('cargo' 'npm')
optdepends=('org.freedesktop.secrets: store API tokens (required to add clusters)')
options=('!lto' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
# Filled in when a release is published to the AUR (.github/workflows/aur.yml).
sha256sums=('88fe922369539c92f5cb08962e0c5611152f2e237fe0ea102476465bf0021678')

prepare() {
  cd "$pkgname-$pkgver"
  npm ci --no-audit --no-fund
  cd src-tauri
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export CARGO_TARGET_DIR="$PWD/src-tauri/target"
  npm run tauri -- build --no-bundle -- --frozen
}

check() {
  cd "$pkgname-$pkgver/src-tauri"
  export CARGO_TARGET_DIR="$PWD/target"
  # Its pretend server can hang up too early in 0.3.0. Fixed after it; drop the skip then.
  cargo test --frozen -- --skip upload_streams_the_file_in_proxmox_order
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 src-tauri/target/release/quorate -t "$pkgdir/usr/bin"
  install -Dm644 packaging/quorate.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 src-tauri/icons/128x128.png "$pkgdir/usr/share/icons/hicolor/128x128/apps/quorate.png"
  install -Dm644 LICENSE THIRD-PARTY-LICENSES.txt -t "$pkgdir/usr/share/licenses/$pkgname"
}
