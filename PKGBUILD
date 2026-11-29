# Maintainer: Harryhaha <harry_haha@foxmail.com>
# Contributor: BryanLiang <liangrui.ch@gmail.com>

pkgname=go-musicfox-bin
_pkgname=go-musicfox
pkgver=5.2.0
pkgrel=1
pkgdesc='Command-line Netease Cloud Music written in Go. (Precompiled version)'
url='https://github.com/go-musicfox/go-musicfox'
license=('GPL-3.0-or-later')
arch=('x86_64' 'aarch64' 'armv7h')
provides=("${_pkgname}")
conflicts=("${_pkgname}" "${_pkgname}-git")
depends=('alsa-lib' 'flac1.3')

source_x86_64=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_linux_amd64.zip")
source_aarch64=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_linux_arm64.zip")
source_armv7h=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_linux_arm.zip")

sha256sums_x86_64=('c0479ebd88d07b13bd7628c0fbcc62a5555c9a0c40f3b568573e9faba1a82e5f')
sha256sums_aarch64=('f6bb91a50a9756167d9edfa6425fbe922c6c5797c078d530129cd57116d07d1a')
sha256sums_armv7h=('2731b10a58a4b243753e364933f0d9effbce9608ca1ec95bbb4c1f3f2c62a715')

declare -A _archmap=(
  ['x86_64']='amd64'
  ['aarch64']='arm64'
  ['armv7h']='arm'
)

_arch="${_archmap[$CARCH]}"
options=(!strip !debug)

package() {
  cd "${srcdir}/"
  install -Dm 755 "${_pkgname}_${pkgver}_linux_${_arch}/musicfox" -t "${pkgdir}/usr/bin"
}
