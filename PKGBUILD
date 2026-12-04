# Maintainer: Kazuya Takei <myself@attakei.net>

pkgname=firebase-tools-bin
pkgver=15.38.1
pkgrel=1
pkgdesc=" The Firebase Command Line Tools (bundled official standalone binary)"
arch=('x86_64')
url="https://github.com/firebase/firebase-tools"
license=('MIT')
depends=(
  'glibc'
  
  'gcc-libs'
  
)
conflicts=('firebase-tools')
options=('!strip' '!debug')
source=(
    "firebase-tools-linux-15.38.1::https://github.com/firebase/firebase-tools/releases/download/v15.38.1/firebase-tools-linux"
    "LICENSE-15.38.1::https://github.com/firebase/firebase-tools/raw/v15.38.1/LICENSE"
    )
md5sums=(
    'a2620c5164cd2fcd3eeb97700f5e1ee7'
    '6ea8f4d1de9a164d33ffe95483a58af4'
    )

package() {
    binPath=${srcdir}/firebase-tools-linux-15.38.1
    chmod +x ${binPath}
    install -Dm644 "${srcdir}/LICENSE-15.38.1" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm755 "${binPath}" "${pkgdir}/usr/bin/firebase"
    rm ${srcdir}/firebase-tools-linux-*
    rm ${srcdir}/LICENSE-*
}
