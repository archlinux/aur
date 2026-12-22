# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=github_exporter-bin
pkgver=21.7.0
pkgrel=1
pkgdesc="Prometheus exporter for GitHub"
arch=('x86_64' 'aarch64')
url="https://github.com/promhippie/github_exporter"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/github-exporter-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/github-exporter-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('3c771308f9dc922afe61b407070c52b3ddc636c1a6d25c079c7bad6931dd5c3d')
sha256sums_aarch64=('82d8e25eb71307c75f5677cea85dc261134ea88f5cff12f33014e8f051bdc3d9')

package() {
  install -Dm755 "github_exporter" "${pkgdir}/usr/bin/github_exporter"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
