# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=sidecar-bin
pkgver=1.18.0
pkgrel=1
pkgdesc="Diffs, file trees, history and tasks next to your CLI coding agent"
arch=('x86_64' 'aarch64')
url="https://github.com/marcus/sidecar"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/marcus/sidecar/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/sidecar_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/sidecar_${pkgver}_linux_arm64.tar.gz")
sha256sums=('e7a3e9a3051ab2804b2fb9a1471a47489b78c44b7688274210a3a977779828aa')
sha256sums_x86_64=('d8de674a64811fbadd4ef77523e036297ad326b83c42a1ed3a2d3d795de5c7bc')
sha256sums_aarch64=('6174a3d6ee87c01a598c9195954775a06301226ea9117c92abfe2ba33873a991')

package() {
  install -Dm755 "sidecar" "${pkgdir}/usr/bin/sidecar"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
