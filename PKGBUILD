# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=sidecar-bin
pkgver=1.19.0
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
sha256sums_x86_64=('02af6d256e16e3919d9d21d199f759c1ee45a4006224aa2276a416bbbc3e15d5')
sha256sums_aarch64=('c40e2eb7dded6932379d709fc7fa8b814df8345bcfcccd1409dc43470d6b80e0')

package() {
  install -Dm755 "sidecar" "${pkgdir}/usr/bin/sidecar"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
