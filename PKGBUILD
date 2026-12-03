# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=openecraft-bin
_pkgname=openecraft
pkgver=0.1.4
pkgrel=1
pkgdesc="Electrical CAE editor for schematics, reports and 3D panel layout"
arch=('x86_64')
url="https://github.com/nilres/openecraft"
license=('MIT OR Apache-2.0')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libglvnd' 'libx11' 'libxcb' 'libxcursor' 'libxi'
         'libxkbcommon' 'libxkbcommon-x11' 'wayland')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${url}/releases/download/v${pkgver}/OpenECraft-${pkgver}-linux-x86_64.tar.gz")
sha256sums_x86_64=('66002530a07bc7975748e14c7018db1b1bd70799e50ffe532aa983201098d019')

package() {
  cd "${_pkgname}-${pkgver}-linux-x86_64"
  install -Dm755 bin/* -t "${pkgdir}/usr/bin"
  cp -r --no-preserve=ownership share "${pkgdir}/usr/"
  find "${pkgdir}/usr/share" -type d -exec chmod 755 {} +
  find "${pkgdir}/usr/share" -type f -exec chmod 644 {} +
  install -dm755 "${pkgdir}/usr/share/licenses/${pkgname}"
  mv "${pkgdir}/usr/share/doc/${_pkgname}/"{LICENSE-MIT,LICENSE-APACHE,THIRD-PARTY-LICENSES.html,OFL-NotoSans.txt} \
    "${pkgdir}/usr/share/licenses/${pkgname}/"
}
