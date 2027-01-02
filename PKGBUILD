# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=flowpipe-bin
pkgver=1.3.0
pkgrel=1
pkgdesc="Cloud scripting and workflow automation engine"
arch=('x86_64' 'aarch64')
url="https://github.com/turbot/flowpipe"
license=('AGPL-3.0-only')
depends=('glibc' 'libgcc' 'libstdc++')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/turbot/flowpipe/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/flowpipe.linux.amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/flowpipe.linux.arm64.tar.gz")
sha256sums=('8486a10c4393cee1c25392769ddd3b2d6c242d6ec7928e1414efff7dfb2f07ef')
sha256sums_x86_64=('708a9e50d2c5643a61ac6eb229f642059bcfbe1c7f2ffd94649a83dfbaf6f84c')
sha256sums_aarch64=('d4b7e7e0a643a1cfbbda535bebe4a696bc04260e2dd4eeb2a24b938d33d48e20')

package() {
  install -Dm755 "flowpipe" "${pkgdir}/usr/bin/flowpipe"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
