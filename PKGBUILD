# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_basename=Guitar
pkgname=${_basename,,}-bin
pkgver=1.5.0
pkgrel=1
pkgdesc="Open source Git GUI Client"
arch=('x86_64')
url="https://github.com/soramimi/${_basename}"
license=('GPL-2.0-only')

makedepends=('tar')
depends=('glibc' 'libgcc' 'libstdc++' 'zlib' 'zstd' 'openssl' 'qt6-base' 'qt6-svg')

conflicts=("${pkgname%%-bin}")
provides=("${_basename^}")

source_x86_64=("${url}/releases/download/v${pkgver}/${_basename}_${pkgver}_amd64.deb")
sha256sums_x86_64=('176bf2ee3445282bcefda20012dcefc1cc4b7afa6c0a399916fd2aefe1f140c7')

package() {
    cd "${pkgdir}"

    # this extracts all into the pkgdir
    tar -xf "${srcdir}/data.tar.zst"
} 
