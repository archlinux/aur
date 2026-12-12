# Maintainer: Harryhaha <harry_haha@foxmail.com>
# Contributor: BryanLiang <liangrui.ch@gmail.com>

pkgname=go-musicfox-bin
_pkgname=go-musicfox
pkgver=5.3.1
pkgrel=2
pkgdesc='Command-line Netease Cloud Music written in Go. (Precompiled version)'
url='https://github.com/go-musicfox/go-musicfox'
license=('GPL-3.0-or-later')
arch=('x86_64' 'aarch64' 'armv7h')
provides=("${_pkgname}")
conflicts=("${_pkgname}" "${_pkgname}-git")
depends=('alsa-lib' 'flac')
makedepends=('patchelf')

source_x86_64=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_linux_amd64.zip")
source_aarch64=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_linux_arm64.zip")
source_armv7h=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_linux_arm.zip")

sha256sums_x86_64=('f931d738774681885992849f8bbd07bf6f68671c28d3818c9743be18a6d6e54c')
sha256sums_aarch64=('c3091e64f40ddad8d194eedafca2b57eae67f788a7a50c3181d1a0bbd9d63cb4')
sha256sums_armv7h=('dd4d3a17d3ac1e0d4d87c0e2a5c1747b480f59fd1775d0b5f72ce7618f3ad4ac')

declare -A _archmap=(
  ['x86_64']='amd64'
  ['aarch64']='arm64'
  ['armv7h']='arm'
)

_arch="${_archmap[$CARCH]}"
options=(!strip !debug)

prepare() {
  patchelf --replace-needed libFLAC.so.8 libFLAC.so "${_pkgname}_${pkgver}_linux_${_arch}/musicfox"
}

package() {
  cd "${srcdir}/"
  install -Dm 755 "${_pkgname}_${pkgver}_linux_${_arch}/musicfox" -t "${pkgdir}/usr/bin"
}
