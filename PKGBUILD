# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=otel-desktop-viewer-bin
pkgver=0.9.1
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
sha256sums_x86_64=('6800c761a24056bdb62ce96fbfe3e867e8ee423ab52c7d9be1f859ea9506dfbd')
sha256sums_aarch64=('a5a8474d7c1adf38560844ff244d4388432066ec8c7d4da55d3aba612d413ada')

package() {
  install -Dm755 "otel-desktop-viewer" "${pkgdir}/usr/bin/otel-desktop-viewer"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
