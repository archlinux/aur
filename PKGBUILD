# Maintainer:Bipin Kumar <kbipinkumar@pm.me>

pkgname=any2fasta
pkgver=1.0.21
pkgrel=1
pkgdesc="convert various sequence formats to FASTA"
arch=('any')
url="https://github.com/tseemann/any2fasta"
license=('GPL3')
depends=('perl')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/tseemann/any2fasta/archive/refs/tags/v${pkgver}.tar.gz")
b2sums=('a28b3ab6051d73da206b06d4dfc1c3e86f95c5d6ce745183a4735658402b6408199677aa3e3838cecfd32773a565cde01fb16342749eef97e7624bc2a8b2a2f8')

prepare(){
  cd "$pkgname-$pkgver"
  chmod +x any2fasta
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 any2fasta "$pkgdir"/usr/bin/any2fasta
}
