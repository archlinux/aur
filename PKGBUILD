# Maintainer: Aleksandr Ryzhkov <nietonchique@users.noreply.github.com>

pkgname=open-audioctl-driver-razer
pkgver=1.0.0
pkgrel=1
pkgdesc='Razer Hammerhead V3 HyperSpeed USB HID / BLE V4 and Airoha FOTA driver for open-audioctl'
arch=('x86_64')
url='https://github.com/open-audioctl/driver-razer'
license=('LicenseRef-MITNC-1.1')
depends=('open-audioctl' 'hidapi' 'openssl')
makedepends=('cargo' 'pkgconf')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/open-audioctl/driver-razer/releases/download/v${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('4d212b3edb32f24474eab165db27e1a9be92fd70ca2e34a8f56147b528376be3')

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
  install -Dm755 target/release/open-audioctl-driver-razer \
    "${pkgdir}/usr/lib/open-audioctl/drivers/open-audioctl-driver-razer"
  install -Dm644 manifest.toml \
    "${pkgdir}/usr/share/open-audioctl/drivers/razer.toml"
  install -Dm644 udev/70-open-audioctl-driver-razer.rules \
    "${pkgdir}/usr/lib/udev/rules.d/70-open-audioctl-driver-razer.rules"
  install -Dm644 LICENSE \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
