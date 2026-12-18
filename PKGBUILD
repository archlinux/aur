# Maintainer: Sokpiseth Thin <sokpiseth.thin@gmail.com>
pkgname=rustzone-bin
_pkgname=rustzone
pkgver=0.9.1
pkgrel=1
pkgdesc="Native student client for DMU LearningZone (prebuilt binary)"
arch=('x86_64')
url="https://github.com/qwlsp/rustzone"
license=('MIT')
depends=(
  'gstreamer'
  'gst-plugins-base'
  'gst-plugins-good'
  'gst-libav'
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
  'python-gobject: default application icons (with gtk3)'
  'gtk3: default application icons (with python-gobject)'
  'chromium: 1-click DMU SSO sign-in popup'
  'libsecret: store DMU credentials in the system keyring'
  'libnotify: desktop notifications for new grades, slides, and announcements'
)
provides=('rustzone')
conflicts=('rustzone')
options=('!strip')
source=("${_pkgname}-${pkgver}-x86_64.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-x86_64.tar.gz")
sha256sums=('7a26bf59cc10949f33ddc9c226c7d14feea5196abafdf6f43ecd2f8470470dbf')

package() {
  cd "${_pkgname}-${pkgver}"
  install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
  install -Dm644 "${_pkgname}.desktop" "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
  install -Dm644 "${_pkgname}.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/${_pkgname}.svg"
  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
