# Maintainer: Mivik <mivikq@gmail.com>
pkgname=rumu-nightly-bin
pkgver=0.1.0.nightly.202612160825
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
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/rumu-dev/rumu/releases/download/nightly/rumu-0.1.0-nightly.202612160825-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('404bd830e66e949d55ceb13b003d9f1ae46ae8fb53471c21c462a1ebb6dab182')
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/rumu-dev/rumu/releases/download/nightly/rumu-0.1.0-nightly.202612160825-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_aarch64=('0eddb5c3af50b82f2962360b61645f85c4a79e0ab4d423b1f6475b9dd8b5f1f3')

package() {
  install -Dm755 "${srcdir}/rumu" "${pkgdir}/usr/bin/rumu"
  install -Dm644 "${srcdir}/rumu.service" "${pkgdir}/usr/lib/systemd/user/rumu.service"
  install -Dm644 "${srcdir}/LICENSE-MIT" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
  install -Dm644 "${srcdir}/LICENSE-APACHE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
