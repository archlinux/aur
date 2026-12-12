# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dzgui-bin
pkgver=7.0.0b32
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
sha256sums_x86_64=('0a6147445c738e42d5e0afc3c432f22f4b5f0fa3fd9c7a4a99f94af126e6f608')

package() {
  install -Dm755 "dzgui/dzgui" "${pkgdir}/usr/bin/dzgui"
  install -Dm644 "dzgui/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
