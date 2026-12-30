# Maintainer: taotieren <admin@taotieren.com>

pkgname=lzma-sdk
pkgver=26.07
pkgrel=1
epoch=
pkgdesc="The LZMA SDK provides the documentation, samples, header files, libraries, and tools you need to develop applications that use LZMA compression."
arch=('any')
url="https://www.7-zip.org/sdk.html"
license=('public domain')
groups=()
depends=('p7zip')
makedepends=()
checkdepends=()
optdepends=()
provides=()
conflicts=()
replaces=()
backup=()
options=('!strip')
install=
changelog=
source=("https://github.com/ip7z/7zip/releases/download/${pkgver}/lzma${pkgver//./}.7z")
noextract=("lzma${pkgver//./}.7z")
sha256sums=('bdea43c68b8b9aabe38b7c7f4ceac5a837ff3bfffa0fa69cdf71f17e3334b609')
#validpgpkeys=()

package() {
    install -dm0755 "${pkgdir}/usr/share/${pkgname}"
    7z x "${srcdir}/lzma${pkgver//./}.7z" -o"${pkgdir}/usr/share/${pkgname}"
}
