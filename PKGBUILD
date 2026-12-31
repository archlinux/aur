# Maintainer: Aleksandr Ryzhkov <nietonchique@users.noreply.github.com>

pkgname=open-audioctl-driver-sony
pkgver=1.0.0
pkgrel=1
pkgdesc='Sony WH-1000XM6 MDR v2 and Airoha FOTA driver for open-audioctl'
arch=('x86_64')
url='https://github.com/open-audioctl/driver-sony'
license=('LicenseRef-MITNC-1.1')
depends=('open-audioctl' 'bluez-utils' 'openssl')
makedepends=('cargo' 'pkgconf')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/open-audioctl/driver-sony/releases/download/v${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('ede500988a5370c1464f3968cfca6ae533b9c53b41e003d7cdbaf25b81e71e9b')

build() {
  cd "$srcdir/$pkgname-$pkgver"
  cargo build --frozen --release
}

check() {
  cd "$srcdir/$pkgname-$pkgver"
  cargo test --frozen
}

package() {
  cd "$srcdir/$pkgname-$pkgver"
  install -Dm755 target/release/open-audioctl-driver-sony \
    "${pkgdir}/usr/lib/open-audioctl/drivers/open-audioctl-driver-sony"
  install -Dm644 manifest.toml \
    "${pkgdir}/usr/share/open-audioctl/drivers/sony.toml"
  install -Dm644 LICENSE \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
