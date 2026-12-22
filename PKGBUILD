# Maintainer: TheElevatedOne <adam.mlady@elevated.ovh>

pkgname=limitbatt-bin
_pkgname=limitbatt
pkgver=0.1.0
pkgrel=1
pkgdesc='Set a battery charge limit on a laptop and keep it over boot, sleep and battery swaps (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/TheElevatedOne/limitbatt'
license=('GPL-3.0-or-later')
depends=('glibc')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
# Built by the upstream release workflow; the tarball is laid out for /usr.
options=('!debug')
source_x86_64=("$_pkgname-$pkgver-linux-x86_64.tar.gz::$url/releases/download/$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("$_pkgname-$pkgver-linux-aarch64.tar.gz::$url/releases/download/$pkgver/$_pkgname-$pkgver-linux-aarch64.tar.gz")
sha256sums_x86_64=('07ebe3d3fc31fb736bfd4eb5a5dff2f0196fb05a062d4752a6815cbc428e1bff')
sha256sums_aarch64=('76af66472a91d5596dffcf8d2a892959521e178de529fe4594be01a7c8ca1e9e')

package() {
  cd "$_pkgname-$pkgver-linux-$CARCH"
  cp -a usr "$pkgdir/"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$_pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
