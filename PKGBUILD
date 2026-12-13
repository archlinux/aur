# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=olaf-bin
pkgver=3.4.0
pkgrel=1
pkgdesc="Lightweight, portable acoustic fingerprinting system"
arch=('x86_64' 'aarch64')
url="https://github.com/JorenSix/Olaf"
license=('AGPL-3.0-only')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/JorenSix/Olaf/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/olaf_cli-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/olaf_cli-linux-aarch64.tar.gz")
sha256sums=('d11d906d7e29af95d28b051cd89a064bb25ae27a5c407c9994626c47e13bdc8f')
sha256sums_x86_64=('dc9c337351363ae7c476471b950cb8bd3cf7974af7e0c0ba3cd526f30eccc86d')
sha256sums_aarch64=('2f7c2a2a67d29673d5d743fc093b3b70f3937d9dabc60a188572503c9a4f4a6f')

package() {
  install -Dm755 "olaf" "${pkgdir}/usr/bin/olaf"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
