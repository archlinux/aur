# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=wado-bin
pkgver=0.0.58
pkgrel=1
pkgdesc="Wado programming language"
arch=('x86_64' 'aarch64')
url="https://github.com/wado-lang/wado"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/wado-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/wado-linux-aarch64.tar.gz")
sha256sums_x86_64=('a9bef446d96b3ee6fa627a720525ac159113679c1143c71e87d851738d341922')
sha256sums_aarch64=('6c2671d435bade688335c487d4f6aa9fe944cbbba2338d264b524ef73e1f5301')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="wado-linux-x86_64" ;;
    aarch64) _dir="wado-linux-aarch64" ;;
  esac
  install -Dm755 "${_dir}/wado" "${pkgdir}/usr/bin/wado"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
