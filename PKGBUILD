# Maintainer: Aleksandr Ryzhkov <nietonchique@users.noreply.github.com>

pkgname=open-audioctl-driver-soundcore
pkgver=1.2.0
pkgrel=1
pkgdesc='Soundcore audio devices (dongle & ATT diagnostics) driver for open-audioctl'
arch=('x86_64')
url='https://github.com/open-audioctl/driver-soundcore'
license=('LicenseRef-MITNC-1.1')
depends=('open-audioctl' 'dbus' 'openssl' 'systemd-libs')
makedepends=('cargo' 'pkgconf')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/open-audioctl/driver-soundcore/releases/download/v${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('2239e3a0b0eb3ad5cbb1c1bfefdd68a0b48160fa06c2f5b38d9c76564ec2cd2b')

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
  install -Dm755 target/release/open-audioctl-driver-soundcore \
    "${pkgdir}/usr/lib/open-audioctl/drivers/open-audioctl-driver-soundcore"
  install -Dm644 manifest.toml \
    "${pkgdir}/usr/share/open-audioctl/drivers/soundcore.toml"
  install -Dm644 README.md \
    "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 PROTOCOL.md \
    "${pkgdir}/usr/share/doc/${pkgname}/PROTOCOL.md"
  install -Dm644 LICENSE \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
