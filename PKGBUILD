# Maintainer: kobe koto <k at koto dot cc>
# Contributor:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>

_pkgname="ksud"
pkgname="${_pkgname}-bin"
pkgver=3.3.2
pkgrel=1
pkgdesc="KernelSU userspace CLI"
arch=(
  'aarch64'
  'x86_64'
)
url="https://kernelsu.org/guide/installation.html#use-the-command-line"
_url="https://github.com/tiann/KernelSU"
license=(
  'GPL-3.0-or-later'
)
depends=(
  'magiskboot'
)
provides=(
  "${_pkgname}"
)
conflicts=(
  "${_pkgname}"
)
_pkgsrc="${_pkgname}-${pkgver}"
source=(
  "${_pkgsrc}-LICENSE::${_url}/raw/refs/tags/v${pkgver}/LICENSE"
)
source_aarch64=(
  "${_pkgsrc}-aarch64::${_url}/releases/download/v${pkgver}/${_pkgname}-aarch64-unknown-linux-musl"
)
source_x86_64=(
  "${_pkgsrc}-x86_64::${_url}/releases/download/v${pkgver}/${_pkgname}-x86_64-unknown-linux-musl"
)
sha256sums=('3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
sha256sums_aarch64=('f8315b6f2cc7c69f1998eea7604bd2a79e12d5a07aad8bec04ee1d825823a366')
sha256sums_x86_64=('a9c4fffe1750e13e7f354fa68f59b70ca6c63c3e2c507a6e335fa5658a775b28')

package() {
  cd "${srcdir}"
  install -vDm755 "${_pkgsrc}-${CARCH}" "${pkgdir}/usr/bin/${_pkgname}"
  install -vDm644 "${_pkgsrc}-LICENSE"  "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
}
