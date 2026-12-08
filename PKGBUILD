# Maintainer: Nikita Kolmogorov <ubuntu@borodutch.com>
# Made from linux/packaging/aur/PKGBUILD in https://github.com/backmeupplz/plaintext: its test-builds workflow fills
# in the version and the sum and pushes it here for each test build.
pkgname=plaintext-desktop-bin
pkgver=0.1.5_test.227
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
sha256sums_x86_64=('5a68f519de15e4d1936485201bc489c352a13557903f58ab0167d2aff9b7ac6f')

package() {
  cp -a usr "$pkgdir/"
  mv "$pkgdir/usr/share/licenses/plaintext-desktop" "$pkgdir/usr/share/licenses/$pkgname"
}
