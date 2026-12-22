# Maintainer: Hao Long <aur@esd.cc>

pkgname=gosec-bin
pkgver=2.31.0
pkgrel=1
pkgdesc="Inspects source code for security problems by scanning the Go AST"
arch=("x86_64")
url="https://github.com/securego/gosec"
license=("Apache")
source=("https://github.com/securego/gosec/releases/download/v${pkgver}/gosec_${pkgver}_linux_amd64.tar.gz")
b2sums=('3f5e0e27fc10b3994e14bec123d7a51dcb570bd0b697b1d9774c3bab90a26d8c1f3254e6ecce4212bbec885c5eaf36d5d9adbdad2a3a203ba575a1b7b129fefd')

package() {
    install -Dm644 LICENSE.txt "$pkgdir"/usr/share/licenses/$pkgname/LICENSE
    install -Dm755 gosec ${pkgdir}/usr/bin/gosec
}
