# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_basename=bashman
_prefix=cargo
pkgname=${_basename}-bin
pkgver=0.10.4
pkgrel=1
pkgdesc="Cargo plugin that helps you generate BASH completions and/or MAN pages for your Rust apps using metadata from your projects' Cargo.toml manifests"
arch=('x86_64')
url="https://github.com/Blobfolio/${_basename}"
license=('WTFPL')
conflicts=("${_basename}")
provides=("${_prefix}-${_basename}")
makedepends=('tar')
depends=('glibc' 'gcc-libs')

source_x86_64=("${url}/releases/download/v${pkgver}/${_prefix}-${_basename}_${pkgver}-${pkgrel}_amd64.deb")
sha256sums_x86_64=('55a6323cc5b1c97c28ff060041b8e183d6821160a889c0c5c0deee34f7ed7e6b')

package() {
    cd "${pkgdir}"

    # this extracts all into the pkgdir
    tar -xf "${srcdir}/data.tar.zst"
} 
