# Maintainer: troldand
# Contributor: Wei Zhu <yesmeck@gmail.com>

pkgname=paper-desktop-bin
_pkgname=paper-desktop
pkgver=0.5.20
# ToDesktop build id, see https://download.paper.design/apt/dists/stable/main/binary-amd64/Packages
_build=261216k8c31fnyo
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
sha256sums_x86_64=('81f3c2a4666597cbff7280db91e7908ab720d1fbc0220c2e50a30d5f515b58e2')
sha256sums_aarch64=('540e17bddd70375382151eaede529d166842397a350238e93fbebd22eec80877')

package() {
  # makepkg already unpacked the .deb; the data archive keeps upstream's file modes.
  bsdtar -xf "${srcdir}/data.tar.xz" -C "${pkgdir}" --exclude='./usr/share/doc'

  install -d "${pkgdir}/usr/bin"
  ln -s "/opt/Paper/${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"

  install -d "${pkgdir}/usr/share/licenses/${pkgname}"
  ln -s /opt/Paper/LICENSE.electron.txt "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.electron.txt"
  ln -s /opt/Paper/LICENSES.chromium.html "${pkgdir}/usr/share/licenses/${pkgname}/LICENSES.chromium.html"
}
