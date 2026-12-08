# Maintainer: Nikita Kolmogorov <ubuntu@borodutch.com>
# Made from linux/packaging/aur/PKGBUILD in https://github.com/backmeupplz/plaintext: its test-builds workflow fills
# in the version and the sum and pushes it here for each test build.
pkgname=plaintext-desktop-bin
pkgver=0.1.5_test.230
pkgrel=1
pkgdesc='Password manager that encrypts your vaults on your devices before any server sees them'
arch=('x86_64')
url='https://getplaintext.org'
license=('MIT')
depends=('gtk4' 'libadwaita' 'glib2' 'cairo' 'pango' 'libgcc' 'glibc' 'hicolor-icon-theme')
optdepends=('plaintext-bin: the plaintext command line'
            'fprintd: fingerprint unlock'
            'gnome-keyring: keeps the Secret Key, and fingerprint unlock, in a Secret Service'
            'kwallet: keeps the Secret Key, and fingerprint unlock, in a Secret Service on KDE'
            'howdy: face unlock, which asks polkit')
provides=('plaintext-desktop')
conflicts=('plaintext-desktop')
options=('!debug' '!strip') # built and stripped already
# pkgrel in the local name, so a rebuild (next pkgrel) never meets an AUR helper's cached copy of the old tarball
source_x86_64=("plaintext-linux-${pkgver//_/-}-$pkgrel-$CARCH.tar.gz::https://github.com/backmeupplz/plaintext/releases/download/apps-${pkgver//_/-}/plaintext-linux-${pkgver//_/-}-$CARCH.tar.gz")
sha256sums_x86_64=('2840ed3e99c21d8a3cd09e91137da270d46dcdb24adc99e4d64cb93ff78a813d')

package() {
  cp -a usr "$pkgdir/"
  mv "$pkgdir/usr/share/licenses/plaintext-desktop" "$pkgdir/usr/share/licenses/$pkgname"
}
