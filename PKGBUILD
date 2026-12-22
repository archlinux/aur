# Maintainer: Mivik <mivikq@gmail.com>
pkgname=rumu-nightly-bin
pkgver=0.1.0.nightly.202612220013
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
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/rumu-dev/rumu/releases/download/nightly/rumu-0.1.0-nightly.202612220013-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('7e23b47c762d0b8ae118cff1f654c8e40a08d3f76da9f8c9e79e5fc4f1d05f79')
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/rumu-dev/rumu/releases/download/nightly/rumu-0.1.0-nightly.202612220013-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_aarch64=('e1458eb445114a135f9c2d6cef6056145e379f7bab0e29f776629669c43fbc4f')

package() {
  install -Dm755 "${srcdir}/rumu" "${pkgdir}/usr/bin/rumu"
  install -Dm644 "${srcdir}/rumu.service" "${pkgdir}/usr/lib/systemd/user/rumu.service"
  install -Dm644 "${srcdir}/LICENSE-MIT" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
  install -Dm644 "${srcdir}/LICENSE-APACHE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
