# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tkcon
pkgver=2.7.11
pkgrel=1
pkgdesc="Enhanced Tk console for Tcl with history, completion and tabs"
arch=('any')
url="https://github.com/wjoye/tkcon"
license=('TCL')
depends=('hicolor-icon-theme' 'tcl' 'tk')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('957e2908b00accef13e6a18059cc898aa95c5b4ac4e561f1d55035e054925fdb')

prepare() {
  cd "${pkgname}-${pkgver}"
  sed -i '/^Encoding=/d; s/^Icon=.*/Icon=tkcon/' tkcon-console.desktop
}

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm755 tkcon.tcl "${pkgdir}/usr/bin/tkcon"
  install -Dm644 tkcon.tcl pkgIndex.tcl -t "${pkgdir}/usr/lib/tcl8.6/${pkgname}"
  install -Dm644 docs/tkcon.1.man "${pkgdir}/usr/share/man/man1/tkcon.1"
  install -Dm644 docs/tkconrc.5.man "${pkgdir}/usr/share/man/man5/tkconrc.5"
  local _page
  for _page in dump idebug observe tkcon; do
    install -Dm644 "docs/${_page}.n.man" "${pkgdir}/usr/share/man/mann/tkcon-${_page}.n"
  done
  install -Dm644 tkcon-console.desktop "${pkgdir}/usr/share/applications/tkcon.desktop"
  install -Dm644 icons/tkcon-small48.png "${pkgdir}/usr/share/icons/hicolor/48x48/apps/tkcon.png"
  install -Dm644 docs/*.html docs/*.css docs/*.png -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 docs/license.terms -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
