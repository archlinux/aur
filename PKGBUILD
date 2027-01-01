# Maintainer: Aleksandr Ryzhkov <nietonchique@users.noreply.github.com>

pkgname=open-audioctl-driver-sony
pkgver=1.2.0
pkgrel=1
pkgdesc='Sony audio devices (MDR v2 / FOTA) driver for open-audioctl'
arch=('x86_64')
url='https://github.com/open-audioctl/driver-sony'
license=('LicenseRef-MITNC-1.1')
depends=('open-audioctl' 'bluez-utils' 'openssl')
makedepends=('cargo' 'pkgconf')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/open-audioctl/driver-sony/releases/download/v${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('47ee1d217b587a92ab5b1ae926ccf9929142afd2643d98a22027ef693e48619c')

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
