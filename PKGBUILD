# SPDX-License-Identifier: MIT
# Maintainer: Eduardo Barretto <edusbarretto@gmail.com>
pkgname=nettray
pkgver=0.2.0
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
sha256sums=('1a6731cd61af3ec701f23c978f8343a77985f33c3acd461986994f8a91a2d475')
options=(!lto)

# Where the daemon and tray live; nettray --daemon/--tray and the systemd
# unit both point here.
_libexecdir="/usr/lib/$pkgname"
# Group that owns the daemon's socket: Arch's admin group.
_group=wheel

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

  sed -e "s|@LIBEXEC_DIR@|$_libexecdir|" -e "s|@GROUP@|$_group|" \
    packaging/systemd/nettray-daemon.service |
    install -Dm644 /dev/stdin "$pkgdir/usr/lib/systemd/system/nettray-daemon.service"

  install -Dm644 packaging/xdg/nettray-tray.desktop \
    "$pkgdir/etc/xdg/autostart/nettray-tray.desktop"

  # Default configuration (all values commented out; the daemon falls back
  # to the same defaults when the file is missing).
  install -dm750 "$pkgdir/etc/nettray"
  install -Dm644 packaging/config.toml "$pkgdir/etc/nettray/config.toml"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
