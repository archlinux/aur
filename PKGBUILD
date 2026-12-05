# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=octopool-bin
pkgver=0.10.1
pkgrel=1
pkgdesc="Shared, org-authenticated GitHub read relay and cache"
arch=('x86_64' 'aarch64')
url="https://github.com/openclaw/octopool"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/octopool_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/octopool_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('fca18d11ca7a12effbcc3394588e650046bd0f86ee35eb02211fb4730fb77c66')
sha256sums_aarch64=('478f01f139a5fd61c8b56b199d85b34b89c14da4111c581c838ec16a2e50ca8c')

package() {
  install -Dm755 "octopool" "${pkgdir}/usr/bin/octopool"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
