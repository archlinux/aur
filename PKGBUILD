# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=smfs-bin
pkgver=0.1.1
pkgrel=1
pkgdesc="Filesystem for AI agents with retrieval, memory profiles and sync"
arch=('x86_64' 'aarch64')
url="https://github.com/supermemoryai/smfs"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/supermemoryai/smfs/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/smfs-linux-x64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/smfs-linux-arm64")
sha256sums=('a34709278d72c5b1e6915b0f76983252639f72bdf403e84298be4c31074bd79a')
sha256sums_x86_64=('c1a07320f6d8f9c49048da8140868f1a7f2edfe26efebdbe0f28b1216e62a1d1')
sha256sums_aarch64=('6caf4a57f6e3f01e3c2de9e661bf279f789176e02e3007ed6f9c9db4ac004586')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/smfs"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
