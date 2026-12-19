# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dzgui-bin
pkgver=7.0.0b33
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
sha256sums_x86_64=('5a8c5f5b6a375cb98b4b17e97dd0d16d5af592291f4a02ca6777b0de4bdf91ad')

package() {
  install -Dm755 "dzgui/dzgui" "${pkgdir}/usr/bin/dzgui"
  install -Dm644 "dzgui/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
