# Maintainer: Mivik <mivikq@gmail.com>
pkgname=rumu-nightly-bin
pkgver=0.1.0.nightly.202612312318
pkgrel=1
pkgdesc="Small, calm AI agent with a good memory (nightly build)"
arch=('x86_64' 'aarch64')
url="https://github.com/rumu-dev/rumu"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'libgcc')
provides=('rumu')
conflicts=('rumu')
options=('!debug')
install=rumu.install
source=('rumu.service')
sha256sums=('926d47136c3448c2d986a2df0c3ef363e93a383b9dbcad2c57ac6a40de024511')
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/rumu-dev/rumu/releases/download/nightly/rumu-0.1.0-nightly.202612312318-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('76cd54f9a81f2b890c6be811c20d8957e276a9a1aae62217303395015c5ec3de')
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/rumu-dev/rumu/releases/download/nightly/rumu-0.1.0-nightly.202612312318-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_aarch64=('05f7b80d3c1a358fb98dcfb323b23e224d68541f107754a0a4c1e86e2d3d7b40')

package() {
  install -Dm755 "${srcdir}/rumu" "${pkgdir}/usr/bin/rumu"
  install -Dm644 "${srcdir}/rumu.service" "${pkgdir}/usr/lib/systemd/user/rumu.service"
  install -Dm644 "${srcdir}/LICENSE-MIT" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
  install -Dm644 "${srcdir}/LICENSE-APACHE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
