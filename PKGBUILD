# Maintainer: Mivik <mivikq@gmail.com>
pkgname=rumu-nightly-bin
pkgver=0.1.0.nightly.202612252237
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
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/rumu-dev/rumu/releases/download/nightly/rumu-0.1.0-nightly.202612252237-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('b989ae6fc77a343c7058916e3cf2513578a7c701af06f6a5bb9a888255e602b4')
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/rumu-dev/rumu/releases/download/nightly/rumu-0.1.0-nightly.202612252237-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_aarch64=('096147c9ecad4e2440ad461cd496496fba69c7813b06fcda9153921a6ff41b0b')

package() {
  install -Dm755 "${srcdir}/rumu" "${pkgdir}/usr/bin/rumu"
  install -Dm644 "${srcdir}/rumu.service" "${pkgdir}/usr/lib/systemd/user/rumu.service"
  install -Dm644 "${srcdir}/LICENSE-MIT" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
  install -Dm644 "${srcdir}/LICENSE-APACHE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
