# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=skill-up-bin
pkgver=1.1.0
pkgrel=1
pkgdesc="Evaluate AI agent skills and environments"
arch=('x86_64' 'aarch64')
url="https://github.com/alibaba/skill-up"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/skill-up_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/skill-up_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('b1ae95805eb2309864836dfa1bfa89dc5629762ae7f521c5d62eb772e4b7c3ab')
sha256sums_aarch64=('06978f1af97fb788e5a5342de41d763b000e49f1d226e5cb8ec4050384616e3e')

package() {
  install -Dm755 "skill-up" "${pkgdir}/usr/bin/skill-up"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
