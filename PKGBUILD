# Maintainer: legit{biz} research <research at legitbiz dot xyz>
pkgname=lockbox-bin
_pkgname=lockbox
pkgver=1.0.0
pkgrel=1
pkgdesc="Encrypt folders into age vaults, shred originals, share zero-knowledge links"
arch=('x86_64' 'aarch64' 'armv7h')
url="https://github.com/legitbizXYZ/lockbox"
license=('MIT')
provides=('lockbox')
conflicts=('lockbox')
options=('!debug' '!strip')
source_x86_64=("$_pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/${_pkgname}_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("$_pkgname-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/${_pkgname}_${pkgver}_linux_arm64.tar.gz")
source_armv7h=("$_pkgname-$pkgver-armv7h.tar.gz::$url/releases/download/v$pkgver/${_pkgname}_${pkgver}_linux_armv7.tar.gz")
sha256sums_x86_64=('189401f26587e77a5e6432be3673f4426f40193faa4e145c7e705ebfb96bfe54')
sha256sums_aarch64=('1b7a464620ac16a03c39db796291422d5cc2f9f0ca222160d2a067a10ccda8c5')
sha256sums_armv7h=('b74d12bc8330a397ea252631fffbf97f5a7a9939d10b7afb70877443cedc8482')

package() {
  install -Dm755 lockbox "$pkgdir/usr/bin/lockbox"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
