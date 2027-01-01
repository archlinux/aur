# Maintainer: Aleksandr Ryzhkov <nietonchique@users.noreply.github.com>

pkgname=open-audioctl-driver-technics
pkgver=1.2.1
pkgrel=1
pkgdesc='Technics audio devices (RFCOMM/BLE, PEQ, SDM FOTA) driver for open-audioctl'
arch=('x86_64')
url='https://github.com/open-audioctl/driver-technics'
license=('LicenseRef-MITNC-1.1')
depends=('open-audioctl' 'bluez-utils' 'openssl')
makedepends=('cargo' 'pkgconf')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/open-audioctl/driver-technics/releases/download/v${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('b4f93fda2b8524944dcd37db6b2c4c8d5d8d4c7c8ee291406f7ee4467afc84b4')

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
