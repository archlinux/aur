# Maintainer: Aleksandr Ryzhkov <nietonchique@users.noreply.github.com>

pkgname=open-audioctl-driver-technics
pkgver=1.0.0
pkgrel=1
pkgdesc='Out-of-process open-audioctl driver for Technics Bluetooth earbuds (EAH-AZ100)'
arch=('x86_64')
url='https://github.com/open-audioctl/driver-technics'
license=('LicenseRef-MITNC-1.1')
depends=('open-audioctl' 'bluez-utils' 'openssl')
makedepends=('cargo' 'pkgconf')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/open-audioctl/driver-technics/releases/download/v${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('6c101457a4ce5bd595c5419171274a09df1644442da3a5ad08f24b2b7799da04')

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
