# Maintainer: Sokpiseth Thin <sokpiseth.thin@gmail.com>
pkgname=rustzone-bin
_pkgname=rustzone
pkgver=0.8.1
pkgrel=1
pkgdesc="Native student client for DMU LearningZone (prebuilt binary)"
arch=('x86_64')
url="https://github.com/qwlsp/rustzone"
license=('MIT')
depends=(
  'fontconfig'
  'gcc-libs'
  'glibc'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'vulkan-icd-loader'
  'xdg-utils'
)
optdepends=(
  'chromium: 1-click DMU SSO sign-in popup'
  'libsecret: store DMU credentials in the system keyring'
  'libnotify: desktop notifications for new grades, slides, and announcements'
)
provides=('rustzone')
conflicts=('rustzone')
options=('!strip')
source=("${_pkgname}-${pkgver}-x86_64.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-x86_64.tar.gz")
sha256sums=('7b90c82eb56c1c44423bc496f981272bcd95c331f9a4c08d326a0c8e17bc44ff')

package() {
  cd "${_pkgname}-${pkgver}"
  install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
  install -Dm644 "${_pkgname}.desktop" "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
  install -Dm644 "${_pkgname}.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/${_pkgname}.svg"
  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
