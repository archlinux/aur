# Maintainer: szdytom <szdytom@users.noreply.github.com>
# LocalSend CLI - https://localsend.org/

pkgname=localsend-cli-bin
pkgver=1.19.1
pkgrel=1
pkgdesc="An open-source cross-platform alternative to AirDrop (CLI version)"
arch=('x86_64' 'aarch64')
url="https://github.com/localsend/localsend"
license=('AGPL-3.0-only')
depends=('glibc' 'libgcc')

source_x86_64=("https://github.com/localsend/localsend/releases/download/v${pkgver}/LocalSend-CLI-${pkgver}-linux-x86-64.tar.gz")
source_aarch64=("https://github.com/localsend/localsend/releases/download/v${pkgver}/LocalSend-CLI-${pkgver}-linux-arm-64.tar.gz")
sha256sums_x86_64=('25c1c91cfb2f13cbe316441f087887174dad9891975d4005306af12461d590b2')
sha256sums_aarch64=('2f472d5da0fe2cf941503506e687d5e6dcd02bd315265506e925ac5a86a2ba65')

build() {
  :
}

package() {
  install -Dm755 "$srcdir/localsend-cli" -t "$pkgdir/usr/bin"
}
