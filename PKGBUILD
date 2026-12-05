pkgname=enumctl-bin
pkgver=2026.12.2
pkgrel=1
pkgdesc="CLI tool for enum"
arch=('x86_64' 'aarch64')
url="https://enum.co/"
keywords=('enum' 'cli' 'command-line' 'enumctl')
license=('Apache-2.0')
depends=('glibc')

source_x86_64=("enumctl-x86_64::https://dl.enum.co/enumctl/${pkgver}/enumctl-linux-amd64")
source_aarch64=("enumctl-aarch64::https://dl.enum.co/enumctl/${pkgver}/enumctl-linux-arm64")

sha256sums_x86_64=('52ece9c18437b457421833b31de4fe7dcf58d9986e6f101bbf58a4e5e7e1556a')
sha256sums_aarch64=('46807bed530fd8091b6b72f55694a4ffcb00b712003d764dbb42df200cc7d15e')

package() {
  install -Dm755 enumctl-$CARCH "$pkgdir/usr/bin/enumctl"
}
