# Maintainer: TheElevatedOne <adam.mlady@elevated.ovh>

pkgname=libddcci-bin
_pkgname=libddcci
pkgver=0.5.0
pkgrel=1
pkgdesc='DDC/CI (VESA MCCS) C Library (prebuilt)'
arch=('x86_64')
url='https://github.com/TheElevatedOne/libddcci'
license=('MIT')
depends=('glibc')
optdepends=('i2c-tools: i2c group and udev rules for /dev/i2c-* access')
provides=("$_pkgname=$pkgver" 'libddcci.so=1-64')
conflicts=("$_pkgname")
options=('!debug')
# Built by upstream's "Release tarball" workflow from the tag, laid out for /usr
source=("$_pkgname-$pkgver-linux-x86_64.tar.gz::$url/releases/download/$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
sha256sums=('52523b84c3fc8ebfa8d0b8b768e03a56743e6374a565eed0eb64f1e6211687ba')

package() {
  cd "$_pkgname-$pkgver-linux-x86_64"
  cp -a usr "$pkgdir/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$_pkgname/"
}
