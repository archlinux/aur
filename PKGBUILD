# Maintainer: troldand
# Contributor: Wei Zhu <yesmeck@gmail.com>

pkgname=paper-desktop-bin
_pkgname=paper-desktop
pkgver=0.5.19
# ToDesktop build id, see https://download.paper.design/apt/dists/stable/main/binary-amd64/Packages
_build=261113wtgdq1unn
pkgrel=1
pkgdesc="Paper is a modern and powerful design tool that helps you create, share, and ship your best work."
arch=('x86_64' 'aarch64')
url="https://paper.design"
license=('LicenseRef-Paper')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'gtk3'
  'libnotify'
  'libsecret'
  'libxss'
  'libxtst'
  'nss'
  'util-linux-libs'
  'xdg-utils'
)
optdepends=('libappindicator-gtk3: tray icon')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_src="https://download.paper.design/apt/${_pkgname}-${pkgver}-build-${_build}"
source_x86_64=("${_pkgname}-${pkgver}-x86_64.deb::${_src}-amd64.deb")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.deb::${_src}-arm64.deb")
sha256sums_x86_64=('1c9b46f96021f339b6b55e068d68d726f213edac3d2dbdc83fc814df8bbb307f')
sha256sums_aarch64=('41e261823fb3cef72670c808b098d10b75a6b15d65c6cb289f5df99864f19363')

package() {
  # makepkg already unpacked the .deb; the data archive keeps upstream's file modes.
  bsdtar -xf "${srcdir}/data.tar.xz" -C "${pkgdir}" --exclude='./usr/share/doc'

  install -d "${pkgdir}/usr/bin"
  ln -s "/opt/Paper/${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"

  install -d "${pkgdir}/usr/share/licenses/${pkgname}"
  ln -s /opt/Paper/LICENSE.electron.txt "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.electron.txt"
  ln -s /opt/Paper/LICENSES.chromium.html "${pkgdir}/usr/share/licenses/${pkgname}/LICENSES.chromium.html"
}
