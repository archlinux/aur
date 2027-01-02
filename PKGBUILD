# Maintainer: Aaron Fischer <mail@aaron-fischer.net>

pkgname=pablodraw
pkgver=3.3.14
pkgrel=2
pkgdesc="An ANSI/ASCII art editor and viewer with multi-user capabilities"
arch=("x86_64")
url="https://github.com/cwensley/pablodraw"
license=("custom")
depends=("gtk3" "gcc-libs" "glibc" "icu")
# Stripping destroys the .NET bundle embedded in the executable
options=("!strip")
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/cwensley/pablodraw/releases/download/${pkgver}-beta/pablodraw-linux-x64.tar.gz")
sha512sums=("1cfb6181cb5cdd9050c70adf5e930a54119097c2454891f3dad4c50895f4f959bc5b2aee30b472ba3db84ee8bf2246fd666f9bdb7e9608dcc60f6f5d20ae4a23")

package() {
    install -m 755 -d "${pkgdir}/usr/bin"
    install -m 755 "${srcdir}/PabloDraw" "${pkgdir}/usr/bin/pablodraw"
}
