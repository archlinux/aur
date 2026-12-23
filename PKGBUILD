pkgname=erigon-bin
pkgdesc='Ethereum implementation on the efficiency frontier. Binary distribution'
pkgver=3.9.0
pkgrel=1
url='https://github.com/erigontech/erigon'
provides=('erigon')
conflicts=('erigon')
arch=('x86_64')
license=('GPL3')
source=("https://github.com/erigontech/erigon/releases/download/v3.9.0/erigon_v3.9.0_linux_amd64.tar.gz")
b2sums=('40f54a3ae6ce3c1a7f5bc7d51ee56cfd6fdba4e1167d1281a4739b8f5f1086678b445e36e508db3160ef53be247eaf5bd6eca56e5c9c0ccaed2791b85d1f1f4e')

package() {
    install -Dm755 erigon "${pkgdir}"/usr/bin/erigon
}
