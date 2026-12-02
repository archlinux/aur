pkgname=erigon-bin
pkgdesc='Ethereum implementation on the efficiency frontier. Binary distribution'
pkgver=3.8.3
pkgrel=1
url='https://github.com/erigontech/erigon'
provides=('erigon')
conflicts=('erigon')
arch=('x86_64')
license=('GPL3')
source=("https://github.com/erigontech/erigon/releases/download/v3.8.3/erigon_v3.8.3_linux_amd64.tar.gz")
b2sums=('2908b9b27487304220a825307f4fbab5016c02a9775fb1df2b171e5f3e0bfaeb2e78d6a0423b00577a4fb9cb93fd2c7c818c33d345a5a3bc7c2f47843d89942f')

package() {
    install -Dm755 erigon "${pkgdir}"/usr/bin/erigon
}
