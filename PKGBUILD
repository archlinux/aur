# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=otel-desktop-viewer-bin
pkgver=0.10.0
pkgrel=1
pkgdesc="Local OpenTelemetry viewer for traces, metrics and logs"
arch=('x86_64' 'aarch64')
url="https://github.com/ctrlspice/otel-desktop-viewer"
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'libstdc++')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/otel-desktop-viewer_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/otel-desktop-viewer_linux_arm64.tar.gz")
sha256sums_x86_64=('a1f1d15b7070cfb1e58aabb09c11785a8b138441b76eed53631228b8deaf9d55')
sha256sums_aarch64=('29e303fe5a807711ab1b24596c7da5a022481e23d1a56a9ad18d970bbfd5b2f1')

package() {
  install -Dm755 "otel-desktop-viewer" "${pkgdir}/usr/bin/otel-desktop-viewer"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
