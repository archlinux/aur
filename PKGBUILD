# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dzgui-bin
pkgver=7.0.0b34
pkgrel=1
pkgdesc="DayZ server browser and mod manager"
arch=('x86_64')
url="https://github.com/aclist/dzgui"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/dzgui-${pkgver}-x86_64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('0e25f6dd51241adb86f2ec806dd2d8dc1628bab375c8182c8c130abc9b30b8c7')

package() {
  install -Dm755 "dzgui/dzgui" "${pkgdir}/usr/bin/dzgui"
  install -Dm644 "dzgui/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
