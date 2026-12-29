# Maintainer: mithereal <https://github.com/mithereal//arch-ppa-push>
pkgname=arch-ppa-push
pkgver=0.1.0
pkgrel=2
pkgdesc="Build, GPG-sign, and upload Debian/Ubuntu source packages to Launchpad PPAs from Arch Linux via rootless Podman"
arch=('any')
url="https://github.com/mithereal//arch-ppa-push"
license=('MIT')
depends=(
  'bash'
  'gnupg'
  'podman'
  'tar'
)
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('7631597bbfef20773a9905c0a27e673e49a164f9acac7606819f37c2029e9bc8')

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  install -Dm755 arch-ppa-push "${pkgdir}/usr/bin/arch-ppa-push"
  install -Dm644 arch-ppa-push.1 "${pkgdir}/usr/share/man/man1/arch-ppa-push.1"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
