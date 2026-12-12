# Maintainer: Nikita Kolmogorov <ubuntu@borodutch.com>
# Made from linux/packaging/aur/PKGBUILD in https://github.com/backmeupplz/plaintext: its release workflow fills in the
# version and the sum for each release (from the release's signed SHA256SUMS), and its test-builds workflow for each
# test build, and pushes it here.
pkgname=plaintext-desktop-bin
pkgver=0.1.8_test.267
pkgrel=1
pkgdesc='Password manager that encrypts your vaults on your devices before any server sees them'
arch=('x86_64')
url='https://getplaintext.org'
license=('MIT')
depends=('gtk4' 'libadwaita' 'glib2' 'cairo' 'pango' 'libgcc' 'glibc' 'systemd-libs' 'hicolor-icon-theme')
optdepends=('plaintext-bin: the plaintext command line'
            'fprintd: fingerprint unlock'
            'gnome-keyring: keeps the Secret Key, and fingerprint unlock, in a Secret Service'
            'kwallet: keeps the Secret Key, and fingerprint unlock, in a Secret Service on KDE'
            'howdy: face unlock, which asks polkit')
provides=('plaintext-desktop')
conflicts=('plaintext-desktop')
options=('!debug' '!strip') # built and stripped already
# pkgrel in the local name, so a rebuild (next pkgrel) never meets an AUR helper's cached copy of the old tarball
source_x86_64=("plaintext-linux-${pkgver//_/-}-$pkgrel-$CARCH.tar.gz::https://github.com/backmeupplz/plaintext/releases/download/apps-0.1.8-test.267/plaintext-linux-${pkgver//_/-}-$CARCH.tar.gz")
sha256sums_x86_64=('0b0ec0abb57bc9eb0c6c9d6c8c3d1c78ba1b834a6e75150cb5e03629ebc21334')

package() {
  cp -a usr "$pkgdir/"
  mv "$pkgdir/usr/share/licenses/plaintext-desktop" "$pkgdir/usr/share/licenses/$pkgname"
}
