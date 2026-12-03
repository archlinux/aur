# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=frontier-bin
pkgver=0.122.2
pkgrel=1
pkgdesc="User management platform for identity, access and billing"
arch=('x86_64' 'aarch64')
url="https://github.com/raystack/frontier"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/frontier_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/frontier_Linux_arm64.tar.gz")
sha256sums_x86_64=('7f83518b27401fc2352ed331a3a46b74d357549dcf7d1c0277c2e09b8e9bec0e')
sha256sums_aarch64=('3e21a07b5c2b25c1e930ce99b7eed7065318180bccfa3479793a2c8490f920c9')

package() {
  install -Dm755 "frontier" "${pkgdir}/usr/bin/frontier"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
