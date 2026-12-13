# Maintainer: Mivik <mivikq@gmail.com>
pkgname=rumu-nightly-bin
pkgver=0.1.0.nightly.202612131622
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
sha256sums=('541836b01e9d91406014ce82d32af6b154ba06ded96824610404e37afdc83916')
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/rumu-dev/rumu/releases/download/nightly/rumu-0.1.0-nightly.202612131622-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('076ca26a76643ac0fe0f069b97c1208e8a0fbaf3484521492bf71f2d64730ac2')
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/rumu-dev/rumu/releases/download/nightly/rumu-0.1.0-nightly.202612131622-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_aarch64=('11de102090b5664296fdb084dba77eff8aa87781120c10b200147ef66216105a')

package() {
  install -Dm755 "${srcdir}/rumu" "${pkgdir}/usr/bin/rumu"
  install -Dm644 "${srcdir}/rumu.service" "${pkgdir}/usr/lib/systemd/user/rumu.service"
  install -Dm644 "${srcdir}/LICENSE-MIT" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
  install -Dm644 "${srcdir}/LICENSE-APACHE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
