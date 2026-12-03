# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=another-bin
_pkgname=another
pkgver=1.0.1
pkgrel=1
pkgdesc="Mirror and control Android phones from the desktop, with a CLI and an MCP server"
arch=('x86_64')
url="https://github.com/zfinix/another"
license=('MIT')
depends=('alsa-lib' 'android-tools' 'gtk3' 'webkit2gtk-4.1')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/zfinix/another/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.deb::${url}/releases/download/v${pkgver}/Another_${pkgver}_amd64.deb")
noextract=("${_pkgname}-${pkgver}-x86_64.deb")
sha256sums=('a4e7ee481d42fd4e46eaaec7b5ca7b369e8bf08dff7718561fc4949da6b8d685')
sha256sums_x86_64=('4a3024f045f15941f06c8e14528bc889fe4eea3635005805fd45fcac4a0d50a3')

package() {
  bsdtar -xOf "${_pkgname}-${pkgver}-${CARCH}.deb" 'data.tar.*' | bsdtar -xpf - -C "${pkgdir}"
  ln -sf /usr/bin/adb "${pkgdir}/usr/lib/Another/resources/adb"
  sed -i -e 's/^Categories=$/Categories=Utility;/' -e 's/^Comment=.*/Comment=Mirror and control Android phones/' \
    "${pkgdir}/usr/share/applications/Another.desktop"
  find "${pkgdir}" -type d -exec chmod 755 {} +
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
