# Maintainer: Byeonghoon Yoo <bhyoo@bhyoo.com>
_pkgname=sorime
pkgname=sorime-bin
pkgver=0.5.0
pkgrel=2
pkgdesc='Live voice dictation for KDE Plasma on Wayland (prebuilt binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/isac322/sorime'
license=('MIT')
depends=(
  'breeze-icons'
  'gcc-libs'
  'glibc'
  'kconfig'
  'kde-cli-tools'
  'kdeclarative'
  'kirigami'
  'kirigami-addons'
  'libnotify'
  'libsecret'
  'pipewire'
  'pipewire-audio'
  'qqc2-desktop-style'
  'qt6-base'
  'qt6-declarative'
  'vulkan-icd-loader'
  'wl-clipboard'
)
optdepends=('vulkan-driver: local models on the graphics card and training of wake words')
provides=("sorime=${pkgver}")
conflicts=('sorime')
options=('!strip' '!debug')
install="${pkgname}.install"
source_x86_64=("${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-x86_64-linux.tar.gz")
source_aarch64=("${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-aarch64-linux.tar.gz")
sha256sums_x86_64=('d61d25310ae96b77e1b22dc2277a8289d1004c1c5a48d4375e874fc4905700f6')
sha256sums_aarch64=('92aba9de96066f91134e38440c38c6a51aa66454769c3d27cb482b63007e9109')

prepare() {
  cd "${_pkgname}-${pkgver}-${CARCH}-linux"
  # The archive is made for /usr/local.
  sed -i 's|^Exec=/usr/local/bin/|Exec=/usr/bin/|' share/applications/*.desktop
}

package() {
  cd "${_pkgname}-${pkgver}-${CARCH}-linux"
  install -d "${pkgdir}/usr"
  cp -r --no-preserve=ownership bin lib share "${pkgdir}/usr/"
  mv "${pkgdir}/usr/share/licenses/${_pkgname}" "${pkgdir}/usr/share/licenses/${pkgname}"
}
