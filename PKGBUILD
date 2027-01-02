# Maintainer: Shirow MIURA <shirowmiura at gmail dot com>

pkgname=deltacp
pkgver=0.2.9
pkgrel=1
pkgdesc="A copy tool designed for incremental backup of block devices by utilizing reflink (CoW)"
url="https://codeberg.org/sharow/deltacp"
license=('MIT')
depends=('xxhash')
makedepends=('scdoc')
arch=('x86_64' 'i686')
optdepends=(
    'python: inspectextents script that provides shared-extent analysis'
    'thin-provisioning-tools: CBT support (dm-era and thin-provisioning)'
)
options=(zipman !debug)
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
sha256sums=('9b163d7f315b46a44d1caf613e9fde9e47cd260a79685ba57671bb68190f2194')

build() {
    cd "${srcdir}/${pkgname}"
    make all
}

package() {
    cd "${srcdir}/${pkgname}"

    install -Dm755 deltacp        -t "${pkgdir}/usr/bin/"
    install -Dm755 inspectextents -t "${pkgdir}/usr/bin/"
    install -Dm644 deltacp.1      -t "${pkgdir}/usr/share/man/man1/"
    install -Dm644 LICENSE        -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
