# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=otel-desktop-viewer-bin
pkgver=0.11.2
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
sha256sums_x86_64=('4f40eb6c3dd5767a3c84ed7f9e590dab3ac9881005d4fc1cfcfa8fb0adcd82ee')
sha256sums_aarch64=('162b7cba75364309196a9d9106dda9aa1748a4d0e1c04ad98fcd2e658e2bbe7d')

package() {
  install -Dm755 "otel-desktop-viewer" "${pkgdir}/usr/bin/otel-desktop-viewer"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
