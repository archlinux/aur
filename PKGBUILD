# Maintainer: shbernal <shbernal.01@gmail.com>
# Issues and fixes: https://github.com/shbernal/aur-packages

_pkgname=remder
pkgname=${_pkgname}-bin
pkgver=1.1
pkgrel=1
pkgdesc='Render your markdown in the terminal with lots of bells and whistles'
arch=('x86_64' 'aarch64')
url='https://github.com/Keyboard1000n17/remder'
license=('GPL-3.0-or-later')
depends=('glibc')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
# Bun single-file executable: stripping drops the embedded app
options=('!strip' '!debug')

_release="${url}/releases/download/v${pkgver}"
source_x86_64=("${_pkgname}-${pkgver}-x86_64::${_release}/${_pkgname}-linux-x64")
source_aarch64=("${_pkgname}-${pkgver}-aarch64::${_release}/${_pkgname}-linux-arm64")
sha256sums_x86_64=('558a029f0634956f24843a6a6241073e438c346a30805112d12f2548c0720511')
sha256sums_aarch64=('673f929de9f9d7feb4992aff5ecab38f416429f39270f87fc236194899f0befd')

package() {
  install -Dm755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/${_pkgname}"
}
