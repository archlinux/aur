# Maintainer: LIghtJUNction <lightjunction.me@gmail.com>

pkgname=asmr-git
pkgver=0.11.0.r1.g40b7ea2
pkgrel=1
pkgdesc="Zero-server, self-hosted assembly package manager written in pure x86_64 assembly (git)"
arch=('x86_64')
url="https://github.com/asmrsh/asmr"
license=('MIT')
depends=('binutils' 'curl' 'tar')
makedepends=('git' 'python')
provides=('asmr')
conflicts=('asmr')
options=('!strip' '!debug')
source=("git+https://github.com/asmrsh/asmr.git")
sha256sums=('SKIP')

pkgver() {
    cd "${srcdir}/asmr"
    git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
    cd "${srcdir}/asmr"
    HOME="${srcdir}/.home" ./scripts/bootstrap.sh
}

check() {
    cd "${srcdir}/asmr"
    build/asmr --version
    build/asmr self-test
}

package() {
    cd "${srcdir}/asmr"
    install -Dm755 build/asmr "${pkgdir}/usr/bin/asmr"
    ln -s asmr "${pkgdir}/usr/bin/asmrx"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
