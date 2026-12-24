# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=docktail-bin
pkgver=1.9.4
pkgrel=1
pkgdesc="Label-based Tailscale Services for Docker containers"
arch=('x86_64' 'aarch64')
url="https://github.com/marvinvr/docktail"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/docktail_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/docktail_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('a9ccc74a06e1ae9ab3474209dc4d9d59b2f6774e69c3cecd3c04d9ab087568a0')
sha256sums_aarch64=('2441ddf8365d7fa9efe1c7149569ecb7bf9cb6cf0ea31399409cf2d49fd30078')

package() {
  install -Dm755 "docktail" "${pkgdir}/usr/bin/docktail"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
