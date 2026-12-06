# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pgmon-bin
pkgver=0.8.2
pkgrel=1
pkgdesc="A TUI for monitoring PostgreSQL databases"
arch=('x86_64' 'aarch64')
url="https://github.com/nbari/pgmon"
license=('BSD-3-Clause')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/nbari/pgmon/${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/pgmon-${pkgver}-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/pgmon-${pkgver}-aarch64-unknown-linux-musl.tar.gz")
sha256sums=('04a054f6b24acdc987657cc2f2452b795e76dc2695431e5b8011b30220bff548')
sha256sums_x86_64=('b34236f670a4869e86a4a647406f497e96c1d8f81841adc2f5a542a062adf0d2')
sha256sums_aarch64=('75f70d6a6a461876ef0c696a128071e7e6ccc6aac11493f61dc9585b4359b803')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="pgmon-${pkgver}-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="pgmon-${pkgver}-aarch64-unknown-linux-musl" ;;
  esac
  cd "$_dir"
  install -Dm755 "pgmon" "${pkgdir}/usr/bin/pgmon"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
