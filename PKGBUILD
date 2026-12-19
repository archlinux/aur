# Maintainer: toxdes <hi@toxdes.com>
pkgname=vylk-bin
pkgver=3.1.6
pkgrel=1
pkgdesc="Lightweight, low-resource single-binary markdown notes editor"
arch=('x86_64' 'aarch64')
url="https://vylk.app"
license=('MIT')
depends=()
provides=("vylk=${pkgver}")
conflicts=(vylk)

source_x86_64=("vylk-${pkgver}.tar.gz::https://packages.toxdes.com/releases/vylk_3.1.6_linux_amd64.tar.gz")
sha256sums_x86_64=('7732c9726ec6fce8b24a57da61f3af6a7b392a01c36f09d9caa236350823ce62')

source_aarch64=("vylk-${pkgver}.tar.gz::https://packages.toxdes.com/releases/vylk_3.1.6_linux_arm64.tar.gz")
sha256sums_aarch64=('bc3e6208d0f53ebc01101b2b758c9db8a48554a814d327fcb4eadda622648441')

package() {
  bsdtar -xf "${srcdir}/vylk-${pkgver}.tar.gz" -C "${pkgdir}"
}
