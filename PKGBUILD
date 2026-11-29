# Maintainer: Muflone http://www.muflone.com/contacts/english/
# Contributor: Aelius (find me on Freenode)
# Contributor: callmejoe mrsteve0924@verizon.net

pkgname=gdevilspie
pkgver=0.6
pkgrel=1
pkgdesc='GTK graphical interface for the Devilspie window matching daemon'
arch=('any')
url="https://github.com/mrsteve0924/gdevilspie/tree/python3-gtk3"
license=('GPL-3.0-or-later')
depends=('python' 'python-gobject' 'gtk3' 'libwnck3' 'python-pyxdg' 'procps-ng' 'devilspie')
source=("${pkgname}-${pkgver}.tar.gz"::"https://github.com/mrsteve0924/${pkgname}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('9ce3ecc4d8a9a6bc3e228e5c00858cf4be50b321b1047d97400e1df46267f240')

package() {
  cd "${pkgname}-${pkgver}"
  local site_packages
  site_packages=$(python -c 'import sysconfig; print(sysconfig.get_path("purelib", vars={"base": "/usr"}))')
  install -D -m 755 gdevilspie "${pkgdir}/usr/bin/gdevilspie"
  install -D -m 644 -t "${pkgdir}${site_packages}/gDevilspie" gDevilspie/*.py
  python -m compileall -q -o 0 -o 1 -s "${pkgdir}" -p / "${pkgdir}${site_packages}/gDevilspie"
  install -D -m 644 -t "${pkgdir}/usr/share/gdevilspie" gdevilspie.glade gdevilspie.png
  install -D -m 644 "gdevilspie.desktop" "${pkgdir}/usr/share/applications/gdevilspie.desktop"
  install -D -m 644 "gdevilspie.png" "${pkgdir}/usr/share/pixmaps/gdevilspie.png"
  install -D -m 644 -t "${pkgdir}/usr/share/doc/gdevilspie" "README" "Changelog" "TODO"
}
