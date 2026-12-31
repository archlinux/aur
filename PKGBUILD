# Maintainer: Aleksandr Ryzhkov <nietonchique@users.noreply.github.com>

pkgname=open-audioctl-driver-technics
pkgver=1.1.3
pkgrel=1
pkgdesc='Technics audio devices (RFCOMM/BLE, PEQ, SDM FOTA) driver for open-audioctl'
arch=('x86_64')
url='https://github.com/open-audioctl/driver-technics'
license=('LicenseRef-MITNC-1.1')
depends=('open-audioctl' 'bluez-utils' 'openssl')
makedepends=('cargo' 'pkgconf')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/open-audioctl/driver-technics/releases/download/v${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('93e5279ba3758a2f53c501a01a84fc2312bc119c38edbbe856b4d505e5afb23d')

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
