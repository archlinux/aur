# Maintainer: TheElevatedOne <adam.mlady@elevated.ovh>

pkgname=swapmaid-bin
_pkgname=swapmaid
pkgver=0.1.0
pkgrel=1
pkgdesc='Move swap back into RAM, by hand or with a service once memory use has settled (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/TheElevatedOne/SwapMaid'
license=('GPL-3.0-or-later')
depends=('glibc')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
backup=('etc/swapmaid.conf')
# Built by the upstream release workflow; the tarball is laid out for / (usr and etc).
options=('!debug')
source_x86_64=("$_pkgname-$pkgver-linux-x86_64.tar.gz::$url/releases/download/$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("$_pkgname-$pkgver-linux-aarch64.tar.gz::$url/releases/download/$pkgver/$_pkgname-$pkgver-linux-aarch64.tar.gz")
sha256sums_x86_64=('be5c96a359466b96c17f07462fb48dec26a0ff193b7428b4371b4db8bac4b3b6')
sha256sums_aarch64=('5634b73cc44351bd49e9f00e0ecfecbb021395bbf6c9e2c76e5eb3103e3e6024')

package() {
  cd "$_pkgname-$pkgver-linux-$CARCH"
  cp -a usr etc "$pkgdir/"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$_pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
