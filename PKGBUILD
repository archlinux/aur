# Maintainer: LIghtJUNction <lightjunction.me@gmail.com>

pkgname=asmr-bin
pkgver=0.3.1
pkgrel=1
pkgdesc="Zero-server, self-hosted assembly package manager written in pure x86_64 assembly (prebuilt binary)"
arch=('x86_64')
url="https://github.com/asmrsh/asmr"
license=('MIT')
depends=('binutils' 'curl' 'tar')
provides=('asmr')
conflicts=('asmr')
options=('!strip' '!debug')
source=(
    "asmr-${pkgver}-x86_64-linux.tar.gz::https://github.com/asmrsh/asmr/releases/download/v${pkgver}/asmr-${pkgver}-x86_64-linux.tar.gz"
    "LICENSE-${pkgver}::https://raw.githubusercontent.com/asmrsh/asmr/v${pkgver}/LICENSE"
)
sha256sums=(
    'f92982d0c6ac27836779bcb28935e9f3b598ae8a4d4d39cc768d0f662822b297'
    '97016fcf641f0ebb5c3fb6a0eda2e2bec82aecd443f3acd24a536499d5fa28a4'
)

package() {
    install -Dm755 "${srcdir}/asmr" "${pkgdir}/usr/bin/asmr"
    ln -s asmr "${pkgdir}/usr/bin/asmrx"
    install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
