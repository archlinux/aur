# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=otel-desktop-viewer-bin
pkgver=0.11.0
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
sha256sums_x86_64=('b934b05fc7c77607528e8976006698e7ca99ace60eb96258d4a9809ac9d3f4dc')
sha256sums_aarch64=('7d4965b90a100eaadb6297c58772a1bdd8f0b1cbdc63284dab71bab6f6a27a01')

package() {
  install -Dm755 "otel-desktop-viewer" "${pkgdir}/usr/bin/otel-desktop-viewer"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
