# SPDX-License-Identifier: MIT
# Maintainer: Eduardo Barretto <edusbarretto@gmail.com>
pkgname=nettray
pkgver=0.1.0
pkgrel=1
pkgdesc='Network status system tray (Wi-Fi, wired, VPN, airplane mode) with daemon, tray and CLI'
url='https://github.com/dodys/nettray'
arch=(x86_64)
license=(MIT)
depends=(gcc-libs glibc)
makedepends=(cargo)
optdepends=(
  'iwd: Wi-Fi backend'
  'openvpn: OpenVPN profiles'
  'zenity: GTK passphrase dialog for the tray'
  'kdialog: fallback passphrase dialog for the tray'
)
backup=('etc/nettray/config.toml')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('d09082701ce1841bc42b568591ad9cd753c10b07f864ad176e545658a1c64cf5')
options=(!lto)

# Where the daemon and tray live; nettray --daemon/--tray and the systemd
# unit both point here.
_libexecdir="/usr/lib/$pkgname"

prepare() {
  cd "$pkgname-$pkgver"
  cargo fetch --locked --target="$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export CARGO_TARGET_DIR=target
  export NETTRAY_LIBEXEC_DIR="$_libexecdir"
  cargo build --frozen --release --workspace
}

check() {
  cd "$pkgname-$pkgver"
  cargo test --frozen --workspace
}

package() {
  cd "$pkgname-$pkgver"

  install -Dm755 target/release/nettray "$pkgdir/usr/bin/nettray"
  install -Dm755 target/release/nettray-daemon "$pkgdir$_libexecdir/nettray-daemon"
  install -Dm755 target/release/nettray-tray "$pkgdir$_libexecdir/nettray-tray"

  sed "s|@LIBEXEC_DIR@|$_libexecdir|" packaging/systemd/nettray-daemon.service |
    install -Dm644 /dev/stdin "$pkgdir/usr/lib/systemd/system/nettray-daemon.service"

  install -Dm644 packaging/xdg/nettray-tray.desktop \
    "$pkgdir/etc/xdg/autostart/nettray-tray.desktop"

  # Default configuration (all values commented out; the daemon falls back
  # to the same defaults when the file is missing).
  install -dm750 "$pkgdir/etc/nettray"
  install -Dm644 packaging/config.toml "$pkgdir/etc/nettray/config.toml"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
