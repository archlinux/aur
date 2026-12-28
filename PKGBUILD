# Maintainer:Bipin Kumar <kbipinkumar@pm.me>

pkgname=any2fasta
pkgver=1.0.0
pkgrel=1
pkgdesc="convert various sequence formats to FASTA"
arch=('any')
url="https://github.com/tseemann/any2fasta"
license=('GPL3')
depends=('perl')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/tseemann/any2fasta/archive/refs/tags/v${pkgver}.tar.gz")
b2sums=('6075eb199c5cdb284a7f70fae62e9b68e8260dea67dc80d8b9350e7d7d8d02c3324b18648edb732e94c4b5725a7e992ded1eac3b7d171a3c6d78ee02a3166cfa')

prepare(){
  cd "$pkgname-$pkgver"
  chmod +x any2fasta
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 any2fasta "$pkgdir"/usr/bin/any2fasta
}
