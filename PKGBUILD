# Maintainer: Harryhaha <harry_haha@foxmail.com>
# Contributor: BryanLiang <liangrui.ch@gmail.com>

pkgname=go-musicfox-bin
_pkgname=go-musicfox
pkgver=5.5.0
pkgrel=1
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

sha256sums_x86_64=('04d24b45aba5bf2944f016827b9cd29e52f5ad1ff03a3d8e9c47402de6d00c19')
sha256sums_aarch64=('6e6b701a17f8ad490cdc336bf928437c79fdf312fc23bb7846cdffc306b16a4b')
sha256sums_armv7h=('2569977ea268199e42382c5691fa43cae695144130c4421ab526cfc861b5a94f07b')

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
