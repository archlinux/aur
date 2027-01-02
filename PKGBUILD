# Maintainer: Aleksandr Ryzhkov <nietonchique@users.noreply.github.com>

pkgname=open-audioctl-driver-fifine
pkgver=1.0.0
pkgrel=13
pkgdesc='FIFINE AM8 UAC and BM66PRO RGB boom arm driver for open-audioctl'
arch=('x86_64')
url='https://github.com/open-audioctl/driver-fifine'
license=('LicenseRef-MITNC-1.1')
depends=('open-audioctl' 'alsa-lib' 'libpulse')
makedepends=('cargo' 'pkgconf')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/open-audioctl/driver-fifine/releases/download/v${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('d600b3cfe4a58e3bf1f9cb10e7b2a1c3c1ff3ad775fb2b94b225a3e13a13220c')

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
  install -Dm755 target/release/open-audioctl-driver-fifine \
    "${pkgdir}/usr/lib/open-audioctl/drivers/open-audioctl-driver-fifine"
  install -Dm644 manifest.toml \
    "${pkgdir}/usr/share/open-audioctl/drivers/fifine.toml"
  install -Dm644 udev/70-open-audioctl-driver-fifine.rules \
    "${pkgdir}/usr/lib/udev/rules.d/70-open-audioctl-driver-fifine.rules"
  install -Dm644 README.md \
    "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 PROTOCOL.md \
    "${pkgdir}/usr/share/doc/${pkgname}/PROTOCOL.md"
  install -Dm644 LICENSE \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
