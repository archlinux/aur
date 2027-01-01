# Maintainer: Aleksandr Ryzhkov <nietonchique@users.noreply.github.com>

pkgname=open-audioctl-driver-technics
pkgver=1.2.0
pkgrel=1
pkgdesc='Technics audio devices (RFCOMM/BLE, PEQ, SDM FOTA) driver for open-audioctl'
arch=('x86_64')
url='https://github.com/open-audioctl/driver-technics'
license=('LicenseRef-MITNC-1.1')
depends=('open-audioctl' 'bluez-utils' 'openssl')
makedepends=('cargo' 'pkgconf')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/open-audioctl/driver-technics/releases/download/v${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('5de16e0c6eeae369bd4c61a3631db6a694729365f502c466530d97fbf8bc0b74')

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
  install -Dm755 target/release/open-audioctl-driver-technics \
    "${pkgdir}/usr/lib/open-audioctl/drivers/open-audioctl-driver-technics"
  install -Dm644 manifest.toml \
    "${pkgdir}/usr/share/open-audioctl/drivers/technics.toml"
  install -Dm644 LICENSE \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
