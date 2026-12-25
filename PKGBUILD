

pkgname=uutils-sed
pkgver=0.3.0
pkgrel=2
pkgdesc="Rust implementation of sed"
arch=('x86_64')
url=https://github.com/uutils/sed
license=('MIT')
depends=(libgcc)
makedepends=(rust)
source=("${url}/archive/refs/tags/${pkgver}.tar.gz")
b2sums=('3614731518c22979badcd6a29c145cab4f3b7ba461c3e233b11cd4da7e2b0adfdbf6e79d4316a82ddc65b45f47922aaeb8453f94a5d03f8ba61a9e1088fa61f3')

build(){
  cd sed-$pkgver
  cargo build --release
}

package() {
  cd sed-$pkgver
  install -Dm755 target/release/sed "$pkgdir"/usr/bin/uu-sed
  install -Dm644 "LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname"
}
