# Maintainer: Colin Keenan <colinnkeenan at gmail dot com>

# The program and its command are called aur-update. The package is not,
# because that name belonged to an older, unrelated AUR package.
pkgname=aur-update-checked
_name=aur-update
pkgver=1.0.1
pkgrel=1
pkgdesc="Keeps a folder of AUR package checkouts up to date, with a malware check of every change before it is built"
arch=('any')
url="https://github.com/colinkeenan/aur-update"
license=('GPL-3.0-or-later')
# base-devel: aur-update runs makepkg, which cannot build without it
depends=('bash' 'base-devel' 'coreutils' 'curl' 'diffutils' 'file' 'findutils' 'gawk'
         'git' 'gnupg' 'grep' 'jq' 'libarchive' 'pacman' 'sed' 'sudo')
backup=('etc/aur-update.conf')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('be0dd7ae8919516cc4d6b45198b4a4103723a14a3054bef6b0f9dd6885792f52')

package() {
  cd "$_name-$pkgver"
  install -Dm755 aur-update "$pkgdir/usr/bin/aur-update"
  install -Dm644 aur-update.conf "$pkgdir/etc/aur-update.conf"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
