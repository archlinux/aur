# Maintainer: jakeb-grant
#
# The release archive CI builds (scripts/release/package.sh), installed
# system-wide. The lock screen's helper goes to /usr/lib/strand, where
# strand looks for it, and the lock gets a PAM service of its own.
#
# CI pushes this to the AUR at each release (scripts/release/aur.sh) with
# pkgver, pkgrel and the archive's checksum filled in.
pkgname=strand-bin
pkgver=0.2.2
pkgrel=1
pkgdesc='A toolkit for Wayland shells: bars, launchers, lock screens and panels in one small typed language'
arch=('x86_64')
url='https://strand.jacobgrant.dev'
license=('MIT OR Apache-2.0')
depends=('glibc' 'gcc-libs' 'libpipewire' 'libxkbcommon' 'wayland' 'fontconfig' 'pam')
optdepends=(
  'polkit: the admin password dialog (the polkit service)'
  'greetd: Strand as the login screen (the greetd service)'
  'bluez: the bluetooth service'
  'networkmanager: the network service'
  'iwd: the network service, where NetworkManager is absent'
  'udisks2: the drives service'
  'upower: the battery service'
  'power-profiles-daemon: the power service'
)
provides=('strand')
conflicts=('strand')
backup=('etc/pam.d/strand')
# A -bin package has no sources for a debug package to point at.
options=('!debug')
source=("https://github.com/jakeb-grant/strand/releases/download/v$pkgver/strand-$pkgver-$CARCH-linux.tar.gz"
        'strand.pam')
sha256sums=('ae8f5b53f65875b1fd1167442c2b311850658d7e8cdbb8ef2e3f67788692097b'
            'c6eb27264202e5c7d2e0d0d15f5e6a4e2e0b0c6ac27d97cfffd7600b61198238')

package() {
  cd "strand-$pkgver"
  install -Dm755 strand "$pkgdir/usr/bin/strand"
  install -Dm755 strand-dev "$pkgdir/usr/bin/strand-dev"
  # `strand replay` runs the strand-eval beside strand.
  install -Dm755 strand-eval "$pkgdir/usr/bin/strand-eval"
  # Off PATH: it is the program a password is handed to.
  install -Dm755 strand-auth "$pkgdir/usr/lib/strand/strand-auth"
  install -Dm644 "$srcdir/strand.pam" "$pkgdir/etc/pam.d/strand"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" \
    LICENSE-MIT LICENSE-APACHE THIRD-PARTY-LICENSES.txt
}
