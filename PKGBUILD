# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=otel-desktop-viewer-bin
pkgver=0.10.1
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
sha256sums_x86_64=('2e297440f6c633b194479101561726be635bc19c400c71616b26a92f46ae8bcd')
sha256sums_aarch64=('a5f019ebaa3abf89938fe2e8221c2e456d03944ba871fe6ebf3bf6628a5a45db')

package() {
  install -Dm755 "otel-desktop-viewer" "${pkgdir}/usr/bin/otel-desktop-viewer"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
